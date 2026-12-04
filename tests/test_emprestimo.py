"""Testes do RF01 - elegibilidade e prazo de empréstimo (padrão AAA)."""

import unittest

from src.calculadora_emprestimo import (
    CalculadoraEmprestimo,
    LimiteEmprestimosExcedidoError,
    PerfilUsuario,
)

GRADUACAO = PerfilUsuario.GRADUACAO
POS_GRADUACAO = PerfilUsuario.POS_GRADUACAO
PROFESSOR = PerfilUsuario.PROFESSOR


class TestPrazoELimitePorPerfil(unittest.TestCase):
    """Prazo de devolução e limite de livros simultâneos por perfil."""

    # ---- Graduação (limite 3, prazo 15) ----------------------------------
    def test_ct_rf01_19_graduacao_minimo_valido_retorna_prazo_15(self):
        # Arrange
        calculadora = CalculadoraEmprestimo()

        # Act
        prazo = calculadora.validar_emprestimo(GRADUACAO, 0, 1, False)

        # Assert
        self.assertEqual(prazo, 15)

    def test_ct_rf01_01_graduacao_abaixo_do_limite_retorna_prazo_15(self):
        # Arrange
        calculadora = CalculadoraEmprestimo()

        # Act
        prazo = calculadora.validar_emprestimo(GRADUACAO, 1, 1, False)

        # Assert
        self.assertEqual(prazo, 15)

    def test_ct_rf01_02_graduacao_no_limite_e_aprovada(self):
        # Arrange
        calculadora = CalculadoraEmprestimo()

        # Act
        prazo_so_solicitados = calculadora.validar_emprestimo(GRADUACAO, 0, 3, False)
        prazo_com_atuais = calculadora.validar_emprestimo(GRADUACAO, 2, 1, False)

        # Assert
        self.assertEqual(prazo_so_solicitados, 15)
        self.assertEqual(prazo_com_atuais, 15)

    def test_ct_rf01_03_graduacao_acima_do_limite_e_recusada(self):
        # Arrange
        calculadora = CalculadoraEmprestimo()

        # Act / Assert
        with self.assertRaises(LimiteEmprestimosExcedidoError):
            calculadora.validar_emprestimo(GRADUACAO, 0, 4, False)
        with self.assertRaises(LimiteEmprestimosExcedidoError):
            calculadora.validar_emprestimo(GRADUACAO, 3, 1, False)

    # ---- Pós-Graduação (limite 5, prazo 30) ------------------------------
    def test_ct_rf01_04_pos_abaixo_do_limite_retorna_prazo_30(self):
        # Arrange
        calculadora = CalculadoraEmprestimo()

        # Act
        prazo = calculadora.validar_emprestimo(POS_GRADUACAO, 2, 2, False)

        # Assert
        self.assertEqual(prazo, 30)

    def test_ct_rf01_05_pos_no_limite_e_aprovada(self):
        # Arrange
        calculadora = CalculadoraEmprestimo()

        # Act
        prazo_so_solicitados = calculadora.validar_emprestimo(POS_GRADUACAO, 0, 5, False)
        prazo_com_atuais = calculadora.validar_emprestimo(POS_GRADUACAO, 4, 1, False)

        # Assert
        self.assertEqual(prazo_so_solicitados, 30)
        self.assertEqual(prazo_com_atuais, 30)

    def test_ct_rf01_06_pos_acima_do_limite_e_recusada(self):
        # Arrange
        calculadora = CalculadoraEmprestimo()

        # Act / Assert
        with self.assertRaises(LimiteEmprestimosExcedidoError):
            calculadora.validar_emprestimo(POS_GRADUACAO, 0, 6, False)
        with self.assertRaises(LimiteEmprestimosExcedidoError):
            calculadora.validar_emprestimo(POS_GRADUACAO, 5, 1, False)

    # ---- Professor (limite 10, prazo 45) ---------------------------------
    def test_ct_rf01_07_professor_abaixo_do_limite_retorna_prazo_45(self):
        # Arrange
        calculadora = CalculadoraEmprestimo()

        # Act
        prazo = calculadora.validar_emprestimo(PROFESSOR, 5, 4, False)

        # Assert
        self.assertEqual(prazo, 45)

    def test_ct_rf01_08_professor_no_limite_e_aprovado(self):
        # Arrange
        calculadora = CalculadoraEmprestimo()

        # Act
        prazo_so_solicitados = calculadora.validar_emprestimo(PROFESSOR, 0, 10, False)
        prazo_com_atuais = calculadora.validar_emprestimo(PROFESSOR, 9, 1, False)

        # Assert
        self.assertEqual(prazo_so_solicitados, 45)
        self.assertEqual(prazo_com_atuais, 45)

    def test_ct_rf01_09_professor_acima_do_limite_e_recusado(self):
        # Arrange
        calculadora = CalculadoraEmprestimo()

        # Act / Assert
        with self.assertRaises(LimiteEmprestimosExcedidoError):
            calculadora.validar_emprestimo(PROFESSOR, 0, 11, False)
        with self.assertRaises(LimiteEmprestimosExcedidoError):
            calculadora.validar_emprestimo(PROFESSOR, 10, 1, False)


if __name__ == "__main__":
    unittest.main()
