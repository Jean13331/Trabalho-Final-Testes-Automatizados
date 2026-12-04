"""Regras de negócio da biblioteca universitária (CalculadoraEmprestimo)."""

from decimal import Decimal
from enum import Enum


class PerfilUsuario(Enum):
    GRADUACAO = "GRADUACAO"
    POS_GRADUACAO = "POS_GRADUACAO"
    PROFESSOR = "PROFESSOR"


class CalculadoraEmprestimo:
    def calcular_multa(self, dias_atraso, perfil):
        if dias_atraso <= 3:
            return Decimal("0.00")
        return Decimal("2.50") * dias_atraso
