# Análise Estática

Ferramentas: **pylint 4.1.5** (code smells, convenções, nomenclatura), **radon 6.0.1** (complexidade ciclomática e
índice de manutenibilidade) e **flake8 7.5.0** (estilo PEP 8). Escopo: `src/` e `tests/`.

Comandos:

```
python -m pylint src tests
python -m radon cc src tests -s -a
python -m radon mi src tests -s
python -m flake8 src tests
```

## 1. Apontamentos iniciais (antes da refatoração)

Medidos no commit `7d8527d`, com os 38 testes passando e 100% de cobertura.

| Ferramenta | Resultado inicial                                                                      |
| ---------- | -------------------------------------------------------------------------------------- |
| pylint     | nota **8.02/10**; 45 mensagens, todas de convenção                                      |
| flake8     | **9** violações `E501` (linha > 79 caracteres): 3 em `src/`, 6 em `tests/`              |
| radon cc   | média **A (1,41)**; maior complexidade: `CalculadoraEmprestimo` e `validar_emprestimo` com **B (6)**; `calcular_multa` A (4) |
| radon mi   | `src/calculadora_emprestimo.py` **A (47,95)** (o menor entre os arquivos); `tests/test_multa.py` 75,28; `tests/test_emprestimo.py` 71,36 |

### 1.1 Detalhe dos apontamentos

| #  | Categoria                  | Local                                   | Apontamento                                                                                   | Origem          |
| -- | -------------------------- | --------------------------------------- | --------------------------------------------------------------------------------------------- | --------------- |
| A1 | Documentação (C0115)       | `src/`: 5 classes                       | classes sem docstring (`RegraNegocioError`, `PendenciaFinanceiraError`, `LimiteEmprestimosExcedidoError`, `PerfilUsuario`, `CalculadoraEmprestimo`) | pylint          |
| A2 | Documentação (C0116)       | `src/`: `validar_emprestimo`, `calcular_multa` | métodos públicos sem docstring                                                         | pylint          |
| A3 | Documentação (C0116)       | `tests/`: 38 métodos de teste           | métodos sem docstring (20 em `test_emprestimo.py`, 18 em `test_multa.py`)                      | pylint          |
| A4 | Estilo (E501)              | `src/` (3) e `tests/test_emprestimo.py` (6) | linhas com mais de 79 caracteres                                                         | flake8          |
| A5 | Complexidade ciclomática   | `validar_emprestimo`                    | CC = 6: quatro validações de entrada, pendência e limite no mesmo método                       | radon           |
| A6 | Números mágicos            | `calcular_multa`                        | `3`, `10`, `2.50`, `5.00`, `150.00` literais no corpo do método                                | revisão manual  |
| A7 | Dados paralelos            | módulo                                  | dois dicionários (`LIMITE_LIVROS`, `PRAZO_DIAS`) indexados pelo mesmo enum, separados da definição do perfil | revisão manual  |
| A8 | Duplicação                 | `validar_emprestimo` e `calcular_multa` | a mesma validação de perfil (`isinstance` + `ValueError`) escrita duas vezes                   | revisão manual  |
| A9 | Responsabilidade           | `calcular_multa`                        | validação, escolha de faixa e aplicação do teto no mesmo método                                | revisão manual  |

Nomenclatura: pylint não apontou nomes fora do padrão (snake_case em funções, PascalCase em classes, UPPER_CASE em constantes).

Observação sobre os testes (A3): os nomes dos métodos já carregam o ID do caso (`test_ct_rf02_04_...`) e cada
teste segue AAA com comentários. A decisão foi **não** duplicar esse texto em 38 docstrings e desabilitar
`missing-function-docstring` apenas nos módulos de teste, com justificativa registrada no próprio arquivo.
