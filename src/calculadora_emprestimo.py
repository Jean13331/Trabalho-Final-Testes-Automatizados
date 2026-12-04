"""Regras de negócio da biblioteca universitária.

Componente principal: :class:`CalculadoraEmprestimo`.

* RF01 - elegibilidade e prazo de empréstimo;
* RF02 - cálculo de multa por atraso.

Valores monetários usam :class:`decimal.Decimal` para evitar erros de
arredondamento de ponto flutuante.
"""

from dataclasses import dataclass
from decimal import Decimal
from enum import Enum


class RegraNegocioError(Exception):
    """Operação válida na forma, mas negada por uma regra de negócio."""


class PendenciaFinanceiraError(RegraNegocioError):
    """Empréstimo recusado: multa pendente ou livro em atraso."""


class LimiteEmprestimosExcedidoError(RegraNegocioError):
    """Empréstimo recusado: limite de livros simultâneos excedido."""


@dataclass(frozen=True)
class RegrasPerfil:
    """Regras de empréstimo associadas a um perfil de usuário."""

    limite_livros: int
    prazo_dias: int


class PerfilUsuario(Enum):
    """Perfis de usuário e suas regras de empréstimo (RF01)."""

    GRADUACAO = RegrasPerfil(limite_livros=3, prazo_dias=15)
    POS_GRADUACAO = RegrasPerfil(limite_livros=5, prazo_dias=30)
    PROFESSOR = RegrasPerfil(limite_livros=10, prazo_dias=45)

    @property
    def limite_livros(self) -> int:
        """Quantidade máxima de livros simultâneos."""
        return self.value.limite_livros

    @property
    def prazo_dias(self) -> int:
        """Prazo de devolução, em dias."""
        return self.value.prazo_dias


class CalculadoraEmprestimo:
    """Elegibilidade de empréstimo (RF01) e multa por atraso (RF02)."""

    DIAS_TOLERANCIA = 3
    DIAS_PRIMEIRA_FAIXA = 10
    VALOR_DIA_PRIMEIRA_FAIXA = Decimal("2.50")
    VALOR_DIA_EXCEDENTE = Decimal("5.00")
    MULTA_MAXIMA = Decimal("150.00")

    def validar_emprestimo(
        self,
        perfil,
        livros_atuais,
        livros_solicitados,
        possui_pendencias,
    ):
        """Valida um novo empréstimo e devolve o prazo em dias.

        :raises ValueError: perfil nulo/desconhecido ou quantidades inválidas.
        :raises PendenciaFinanceiraError: multa pendente ou livro em atraso.
        :raises LimiteEmprestimosExcedidoError: soma acima do limite do perfil.
        """
        self._validar_perfil(perfil)
        self._validar_quantidades(livros_atuais, livros_solicitados)

        if possui_pendencias:
            raise PendenciaFinanceiraError(
                "Usuario com multa pendente ou livro em atraso"
            )
        if livros_atuais + livros_solicitados > perfil.limite_livros:
            raise LimiteEmprestimosExcedidoError("Limite de livros excedido")

        return perfil.prazo_dias

    def calcular_multa(self, dias_atraso, perfil):
        """Calcula a multa por atraso, em reais, limitada ao teto.

        :raises ValueError: dias negativos ou perfil nulo/desconhecido.
        """
        self._validar_perfil(perfil)
        if dias_atraso < 0:
            raise ValueError("Dias de atraso nao pode ser negativo")

        if dias_atraso <= self.DIAS_TOLERANCIA:
            return Decimal("0.00")
        return min(self._multa_sem_teto(dias_atraso), self.MULTA_MAXIMA)

    def _multa_sem_teto(self, dias_atraso):
        """Aplica as faixas de cobrança, sem considerar o teto."""
        dias_primeira_faixa = min(dias_atraso, self.DIAS_PRIMEIRA_FAIXA)
        dias_excedentes = max(dias_atraso - self.DIAS_PRIMEIRA_FAIXA, 0)
        return (
            self.VALOR_DIA_PRIMEIRA_FAIXA * dias_primeira_faixa
            + self.VALOR_DIA_EXCEDENTE * dias_excedentes
        )

    @staticmethod
    def _validar_perfil(perfil):
        if not isinstance(perfil, PerfilUsuario):
            raise ValueError("Perfil de usuario nulo ou desconhecido")

    @staticmethod
    def _validar_quantidades(livros_atuais, livros_solicitados):
        if livros_atuais < 0:
            raise ValueError("Livros atuais nao pode ser negativo")
        if livros_solicitados < 1:
            raise ValueError("Livros solicitados deve ser pelo menos 1")
