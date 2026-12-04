"""Testes do RF02 - cálculo de multa por atraso (padrão AAA)."""

import unittest
from decimal import Decimal

from src.calculadora_emprestimo import CalculadoraEmprestimo, PerfilUsuario


class TestMultaIsencaoEPrimeiraFaixa(unittest.TestCase):
    """Isenção (0 a 3 dias) e faixa de R$ 2,50/dia (4 a 10 dias)."""

    def test_ct_rf02_02_zero_dias_nao_cobra_multa(self):
        # Arrange
        calculadora = CalculadoraEmprestimo()

        # Act
        multa = calculadora.calcular_multa(0, PerfilUsuario.GRADUACAO)

        # Assert
        self.assertEqual(multa, Decimal("0.00"))

    def test_ct_rf02_03_um_dia_nao_cobra_multa(self):
        # Arrange
        calculadora = CalculadoraEmprestimo()

        # Act
        multa = calculadora.calcular_multa(1, PerfilUsuario.GRADUACAO)

        # Assert
        self.assertEqual(multa, Decimal("0.00"))

    def test_ct_rf02_04_tres_dias_ultimo_dia_de_tolerancia(self):
        # Arrange
        calculadora = CalculadoraEmprestimo()

        # Act
        multa = calculadora.calcular_multa(3, PerfilUsuario.GRADUACAO)

        # Assert
        self.assertEqual(multa, Decimal("0.00"))

    def test_ct_rf02_05_quatro_dias_cobra_desde_o_primeiro_dia(self):
        # Arrange
        calculadora = CalculadoraEmprestimo()

        # Act
        multa = calculadora.calcular_multa(4, PerfilUsuario.GRADUACAO)

        # Assert
        self.assertEqual(multa, Decimal("10.00"))

    def test_ct_rf02_06_cinco_dias_dentro_da_primeira_faixa(self):
        # Arrange
        calculadora = CalculadoraEmprestimo()

        # Act
        multa = calculadora.calcular_multa(5, PerfilUsuario.GRADUACAO)

        # Assert
        self.assertEqual(multa, Decimal("12.50"))

    def test_ct_rf02_07_dez_dias_ultimo_dia_da_primeira_faixa(self):
        # Arrange
        calculadora = CalculadoraEmprestimo()

        # Act
        multa = calculadora.calcular_multa(10, PerfilUsuario.GRADUACAO)

        # Assert
        self.assertEqual(multa, Decimal("25.00"))


if __name__ == "__main__":
    unittest.main()
