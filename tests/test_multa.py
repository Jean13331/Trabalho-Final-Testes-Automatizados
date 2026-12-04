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


class TestMultaFaixaExcedenteETeto(unittest.TestCase):
    """Faixa de R$ 5,00/dia (acima de 10 dias) e teto de R$ 150,00."""

    def test_ct_rf02_08_onze_dias_primeiro_dia_excedente(self):
        # Arrange
        calculadora = CalculadoraEmprestimo()

        # Act
        multa = calculadora.calcular_multa(11, PerfilUsuario.GRADUACAO)

        # Assert
        self.assertEqual(multa, Decimal("30.00"))

    def test_ct_rf02_09_doze_dias_dentro_da_faixa_excedente(self):
        # Arrange
        calculadora = CalculadoraEmprestimo()

        # Act
        multa = calculadora.calcular_multa(12, PerfilUsuario.GRADUACAO)

        # Assert
        self.assertEqual(multa, Decimal("35.00"))

    def test_ct_rf02_10_trinta_e_quatro_dias_ultimo_dia_abaixo_do_teto(self):
        # Arrange
        calculadora = CalculadoraEmprestimo()

        # Act
        multa = calculadora.calcular_multa(34, PerfilUsuario.GRADUACAO)

        # Assert
        self.assertEqual(multa, Decimal("145.00"))

    def test_ct_rf02_11_trinta_e_cinco_dias_atinge_exatamente_o_teto(self):
        # Arrange
        calculadora = CalculadoraEmprestimo()

        # Act
        multa = calculadora.calcular_multa(35, PerfilUsuario.GRADUACAO)

        # Assert
        self.assertEqual(multa, Decimal("150.00"))

    def test_ct_rf02_12_trinta_e_seis_dias_nao_ultrapassa_o_teto(self):
        # Arrange
        calculadora = CalculadoraEmprestimo()

        # Act
        multa = calculadora.calcular_multa(36, PerfilUsuario.GRADUACAO)

        # Assert
        self.assertEqual(multa, Decimal("150.00"))

    def test_ct_rf02_13_atraso_extremo_respeita_o_teto(self):
        # Arrange
        calculadora = CalculadoraEmprestimo()

        # Act
        multa = calculadora.calcular_multa(10_000, PerfilUsuario.GRADUACAO)

        # Assert
        self.assertEqual(multa, Decimal("150.00"))


if __name__ == "__main__":
    unittest.main()
