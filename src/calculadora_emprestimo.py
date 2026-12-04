"""Regras de negócio da biblioteca universitária (CalculadoraEmprestimo)."""

from decimal import Decimal
from enum import Enum


class RegraNegocioError(Exception):
    pass


class PendenciaFinanceiraError(RegraNegocioError):
    pass


class LimiteEmprestimosExcedidoError(RegraNegocioError):
    pass


class PerfilUsuario(Enum):
    GRADUACAO = "GRADUACAO"
    POS_GRADUACAO = "POS_GRADUACAO"
    PROFESSOR = "PROFESSOR"


LIMITE_LIVROS = {
    PerfilUsuario.GRADUACAO: 3,
    PerfilUsuario.POS_GRADUACAO: 5,
    PerfilUsuario.PROFESSOR: 10,
}

PRAZO_DIAS = {
    PerfilUsuario.GRADUACAO: 15,
    PerfilUsuario.POS_GRADUACAO: 30,
    PerfilUsuario.PROFESSOR: 45,
}


class CalculadoraEmprestimo:
    def validar_emprestimo(self, perfil, livros_atuais, livros_solicitados, possui_pendencias):
        if not isinstance(perfil, PerfilUsuario):
            raise ValueError("Perfil de usuario nulo ou desconhecido")
        if livros_atuais < 0:
            raise ValueError("Livros atuais nao pode ser negativo")
        if livros_solicitados < 1:
            raise ValueError("Livros solicitados deve ser pelo menos 1")
        if possui_pendencias:
            raise PendenciaFinanceiraError("Usuario com multa pendente ou livro em atraso")
        if livros_atuais + livros_solicitados > LIMITE_LIVROS[perfil]:
            raise LimiteEmprestimosExcedidoError("Limite de livros excedido")
        return PRAZO_DIAS[perfil]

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
