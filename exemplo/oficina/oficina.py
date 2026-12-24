"""Orçamento da oficina. Valores em centavos (int)."""
import datetime as dt

REVISAO = 12_000


def orcamento(pecas):
    """Revisão mais as peças: lista de (nome, preço em centavos, tem estoque)."""
    raise NotImplementedError


def dia_pronto(entrada, pecas):
    """Data em que a bicicleta fica pronta, contando só dias úteis depois da entrada."""
    raise NotImplementedError
