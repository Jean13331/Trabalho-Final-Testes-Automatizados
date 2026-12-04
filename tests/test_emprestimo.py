"""Testes do RF01 - elegibilidade e prazo de empréstimo (padrão AAA)."""

import unittest

from src.calculadora_emprestimo import (
    CalculadoraEmprestimo,
    LimiteEmprestimosExcedidoError,
    PendenciaFinanceiraError,
    PerfilUsuario,
    RegraNegocioError,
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


class TestPendenciaFinanceira(unittest.TestCase):
    """Bloqueio por multa pendente ou livro em atraso."""

    def test_ct_rf01_10_pendencia_bloqueia_todos_os_perfis(self):
        # Arrange
        calculadora = CalculadoraEmprestimo()

        for perfil in PerfilUsuario:
            with self.subTest(perfil=perfil.name):
                # Act / Assert
                with self.assertRaises(PendenciaFinanceiraError):
                    calculadora.validar_emprestimo(perfil, 0, 1, True)

    def test_ct_rf01_11_pendencia_prevalece_sobre_o_limite(self):
        # Arrange
        calculadora = CalculadoraEmprestimo()

        # Act / Assert
        with self.assertRaises(PendenciaFinanceiraError):
            calculadora.validar_emprestimo(GRADUACAO, 3, 5, True)

    def test_ct_rf01_12_excecoes_de_regra_compartilham_tipo_base(self):
        # Arrange
        calculadora = CalculadoraEmprestimo()

        # Act / Assert
        with self.assertRaises(RegraNegocioError):
            calculadora.validar_emprestimo(GRADUACAO, 0, 1, True)
        with self.assertRaises(RegraNegocioError):
            calculadora.validar_emprestimo(GRADUACAO, 3, 1, False)

    def test_ct_rf01_12_regra_de_negocio_nao_e_value_error(self):
        # Arrange
        tipo_base = RegraNegocioError

        # Act
        e_value_error = issubclass(tipo_base, ValueError)

        # Assert
        self.assertFalse(e_value_error)


class TestEntradasInvalidasEmprestimo(unittest.TestCase):
    """Perfil nulo/desconhecido e quantidades de livros inválidas."""

    def test_ct_rf01_13_perfil_nulo_lanca_value_error(self):
        # Arrange
        calculadora = CalculadoraEmprestimo()

        # Act / Assert
        with self.assertRaises(ValueError):
            calculadora.validar_emprestimo(None, 0, 1, False)

    def test_ct_rf01_14_perfil_desconhecido_lanca_value_error(self):
        # Arrange
        calculadora = CalculadoraEmprestimo()

        # Act / Assert
        with self.assertRaises(ValueError):
            calculadora.validar_emprestimo("VISITANTE", 0, 1, False)

    def test_ct_rf01_15_livros_atuais_negativos_lancam_value_error(self):
        # Arrange
        calculadora = CalculadoraEmprestimo()

        # Act / Assert
        with self.assertRaises(ValueError):
            calculadora.validar_emprestimo(GRADUACAO, -1, 1, False)

    def test_ct_rf01_16_zero_livros_solicitados_lanca_value_error(self):
        # Arrange
        calculadora = CalculadoraEmprestimo()

        # Act / Assert
        with self.assertRaises(ValueError):
            calculadora.validar_emprestimo(GRADUACAO, 0, 0, False)

    def test_ct_rf01_17_livros_solicitados_negativos_lancam_value_error(self):
        # Arrange
        calculadora = CalculadoraEmprestimo()

        # Act / Assert
        with self.assertRaises(ValueError):
            calculadora.validar_emprestimo(GRADUACAO, 0, -1, False)

    def test_ct_rf01_18_entrada_invalida_prevalece_sobre_pendencia(self):
        # Arrange
        calculadora = CalculadoraEmprestimo()

        # Act / Assert
        with self.assertRaises(ValueError):
            calculadora.validar_emprestimo(GRADUACAO, -1, 1, True)


if __name__ == "__main__":
    unittest.main()
