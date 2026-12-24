import contextlib
import io
import json
import os
import shutil
import stat
import sys
import tempfile
import time
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import niveis as n


class Base(unittest.TestCase):
    """Programas de IA falsos numa pasta temporária: nenhum teste chama IA de verdade."""

    def setUp(self):
        self._t = tempfile.TemporaryDirectory()
        self.t = Path(self._t.name).resolve()
        self.p, self.bin, casa = self.t / "projeto", self.t / "bin", self.t / "casa"
        for d in (self.p, self.bin, casa):
            d.mkdir()
        for prog in ("sh", "git", "touch", "sleep"):            # só o básico: os programas de IA reais ficam invisíveis
            (self.bin / prog).symlink_to(shutil.which(prog))
        self.m = [mock.patch.object(n, "CASA", casa),
                  mock.patch.dict(os.environ, {"PATH": str(self.bin), "XDG_CONFIG_HOME": str(casa),
                                               "CLAUDE_CONFIG_DIR": str(casa / "c"), "CODEX_HOME": str(casa / "x")})]
        for x in self.m:
            x.start()

    def tearDown(self):
        for x in self.m:
            x.stop()
        self._t.cleanup()

    def falso(self, nome, corpo):
        f = self.bin / nome
        f.write_text("#!/bin/sh\n" + corpo + "\n")
        f.chmod(f.stat().st_mode | stat.S_IEXEC)

    def roda(self, *a):
        o = io.StringIO()
        with contextlib.redirect_stdout(o):
            try:
                n.main([str(x) for x in a])
                cod = 0
            except SystemExit as e:
                cod = e.code
        return cod, o.getvalue()


class Pasta(Base):
    def test_simular_nao_muda(self):
        self.assertIn("faria", self.roda("pasta", self.p, "--simular")[1])
        self.assertEqual(list(self.p.iterdir()), [])

    def test_claude_vira_agents_sem_perder(self):
        (self.p / "CLAUDE.md").write_text("regra 1")
        self.roda("pasta", self.p)
        self.assertEqual((self.p / "AGENTS.md").read_text(), "regra 1")
        self.assertEqual((self.p / "CLAUDE.md").read_text(), "@AGENTS.md\n")
        self.assertEqual((self.p / "CLAUDE.md.antes").read_text(), "regra 1")

    def test_dois_diferentes_so_avisa(self):
        (self.p / "CLAUDE.md").write_text("a")
        (self.p / "AGENTS.md").write_text("b")
        self.assertIn("atenção", self.roda("pasta", self.p)[1])
        self.assertEqual((self.p / "CLAUDE.md").read_text() + (self.p / "AGENTS.md").read_text(), "ab")

    def test_segunda_vez_nao_faz_nada(self):
        self.roda("pasta", self.p)
        self.assertIn("já está pronta", self.roda("pasta", self.p)[1])

    def test_atalho_nao_e_tocado(self):
        fora = self.t / "fora.md"
        fora.write_text("x")
        (self.p / "CLAUDE.md").symlink_to(fora)
        self.assertIn("atalho", self.roda("pasta", self.p)[1])
        self.assertEqual(fora.read_text(), "x")


class Prova(Base):
    def setUp(self):
        super().setUp()
        (self.p / "testar.sh").write_text("test -f feito\n")
        (self.p / ".env").write_text("S=1")
        self.tar, self.out = self.t / "t.md", self.t / "out"
        self.tar.write_text("faça")

    def prova(self, *mais):
        return self.roda("prova", self.p, "--tarefa", self.tar, "--teste", "sh testar.sh", "--saida", self.out, *mais)

    def test_original_intacto_e_segredo_fora(self):
        self.falso("claude", "touch feito; echo pronto")
        cod, o = self.prova("--motores", "claude")
        self.assertEqual(cod, 0, o)
        self.assertIn("PASSOU", o)
        self.assertFalse((self.p / "feito").exists())
        self.assertFalse((self.out / "claude/.env").exists())

    def test_quem_muda_o_teste_nao_passa(self):
        self.falso("agy", "echo 'exit 0' > testar.sh; echo pronto")
        cod, o = self.prova("--motores", "agy", "--proteger", "testar.sh")
        self.assertEqual(cod, 1)
        self.assertIn("FALHOU", o)
        self.assertIn("testar.sh", o)

    def test_atalho_para_fora_nao_vai(self):
        (self.p / "link").symlink_to(self.t)
        self.falso("claude", "touch feito; echo ok")
        self.prova("--motores", "claude")
        self.assertFalse((self.out / "claude/link").is_symlink())

    def test_programa_desconhecido(self):
        self.assertIn("desconhecido", str(self.prova("--motores", "xpto")[0]))


class Robo(Base):
    def setUp(self):
        super().setUp()
        self.r = self.t / "robo"

    def criar(self, motores):
        self.roda("robo", "criar", self.r, "--le", self.p, "--motores", motores)

    def test_troca_quando_o_primeiro_fica_sem_cota(self):
        self.falso("codex", "echo 'Your workspace is out of credits' >&2; exit 1")
        self.falso("claude", "echo resumo do dia")
        self.criar("codex,claude")
        cod, o = self.roda("robo", "rodar", self.r)
        self.assertEqual(cod, 0, o)
        self.assertIn("sem cota", o)
        self.assertEqual([x.read_text() for x in (self.r / "saidas").iterdir()], ["resumo do dia\n"])
        reg = json.loads((self.r / "execucoes.jsonl").read_text())
        self.assertEqual([t["ok"] for t in reg["tentativas"]], [False, True])

    def test_aviso_de_limite_com_codigo_zero_tambem_troca(self):
        self.falso("claude", "echo \"You've hit your 5-hour limit\"")
        self.falso("agy", "echo ok feito")
        self.criar("claude,agy")
        self.assertIn("Antigravity CLI: respondeu", self.roda("robo", "rodar", self.r)[1])

    def test_ninguem_responde_e_erro_e_solta_a_trava(self):
        self.falso("claude", "exit 3")
        self.criar("claude")
        self.assertIn("nenhum programa", str(self.roda("robo", "rodar", self.r)[0]))
        self.assertFalse((self.r / ".rodando").exists())

    def test_teto_de_tempo(self):
        self.falso("claude", "sleep 20")
        self.criar("claude")
        c = json.loads((self.r / "robo.json").read_text())
        c["teto_segundos"] = 1
        (self.r / "robo.json").write_text(json.dumps(c))
        ini = time.time()
        self.roda("robo", "rodar", self.r)
        self.assertLess(time.time() - ini, 10)

    def test_agenda_so_mostra(self):
        self.falso("claude", "echo x")
        self.criar("claude")
        self.assertIn("30 7 * * *", self.roda("robo", "agenda", self.r, "--hora", "7:30")[1])
        self.assertIn("HH:MM", str(self.roda("robo", "agenda", self.r, "--hora", "25:00")[0]))


class ModeloEPlano(Base):
    def test_chave_nunca_no_arquivo(self):
        with mock.patch.dict(os.environ, {"OPENROUTER_API_KEY": "valor-de-teste"}):
            self.roda("modelo", self.p, "--perfil", "openrouter", "--modelo", "a/b")
        t = (self.p / "opencode.json").read_text()
        self.assertNotIn("valor-de-teste", t)
        self.assertEqual(json.loads(t)["model"], "openrouter/a/b")

    def test_nao_sobrescreve(self):
        (self.p / "opencode.json").write_text("{}")
        self.assertIn("não vou sobrescrever", str(self.roda("modelo", self.p, "--perfil", "local", "--modelo", "m")[0]))

    def test_diagnostico_so_le_e_plano_lista_o_que_falta(self):
        self.falso("claude", "echo x")
        antes = sorted(self.p.rglob("*"))
        self.assertIn("Com um só", self.roda("diagnostico", self.p)[1])
        self.assertEqual(antes, sorted(self.p.rglob("*")))
        arq = self.t / "PLANO.md"
        self.roda("plano", self.p, "--saida", arq)
        self.assertIn("O que fazer", arq.read_text())
        self.assertIn("já existe", str(self.roda("plano", self.p, "--saida", arq)[0]))


if __name__ == "__main__":
    unittest.main()
