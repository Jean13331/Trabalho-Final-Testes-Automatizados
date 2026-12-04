"""Regras de negócio da biblioteca universitária (CalculadoraEmprestimo)."""

from decimal import Decimal
from enum import Enum


class PerfilUsuario(Enum):
    GRADUACAO = "GRADUACAO"
    POS_GRADUACAO = "POS_GRADUACAO"
    PROFESSOR = "PROFESSOR"


class CalculadoraEmprestimo:
    def calcular_multa(self, dias_atraso, perfil):
        if not isinstance(perfil, PerfilUsuario):
            raise ValueError("Perfil de usuario nulo ou desconhecido")
        if dias_atraso < 0:
            raise ValueError("Dias de atraso nao pode ser negativo")
        if dias_atraso <= 3:
            return Decimal("0.00")
        dias_faixa_1 = min(dias_atraso, 10)
        dias_excedentes = max(dias_atraso - 10, 0)
        multa = Decimal("2.50") * dias_faixa_1 + Decimal("5.00") * dias_excedentes
        return min(multa, Decimal("150.00"))
