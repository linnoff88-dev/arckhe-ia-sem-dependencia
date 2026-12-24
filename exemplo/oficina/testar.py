"""Conferência escrita antes. Nenhuma IA pode mudar este arquivo."""
import datetime as dt
import oficina as o

quarta = dt.date(2027, 1, 6)
tem, falta = ("câmara", 3500, True), ("cassete", 18000, False)
casos = [
    ("só a revisão", o.orcamento([]), 12000),
    ("revisão e peças", o.orcamento([tem, falta]), 33500),
    ("2 dias úteis", o.dia_pronto(quarta, [tem]), dt.date(2027, 1, 8)),
    ("pula o fim de semana", o.dia_pronto(dt.date(2027, 1, 8), []), dt.date(2027, 1, 12)),
    ("peça em falta soma 5 dias", o.dia_pronto(quarta, [falta]), dt.date(2027, 1, 15)),
    ("duas em falta somam 5 só uma vez", o.dia_pronto(quarta, [falta, falta]), dt.date(2027, 1, 15)),
]
erros = [nome for nome, veio, certo in casos if veio != certo]
print("%d de %d conferências passaram" % (len(casos) - len(erros), len(casos)))
raise SystemExit(1 if erros else 0)
