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

## 2. Refatoração aplicada (commit `6dac14d`)

| Apontamento | Correção                                                                                                          |
| ----------- | ----------------------------------------------------------------------------------------------------------------- |
| A1, A2      | docstrings em todas as classes e métodos públicos de `src/`                                                       |
| A3          | `missing-function-docstring` desabilitado só nos módulos de teste, com justificativa no arquivo                   |
| A4          | linhas quebradas/variáveis renomeadas até 79 caracteres                                                           |
| A5          | validações extraídas para `_validar_perfil` e `_validar_quantidades`; `validar_emprestimo` caiu de CC 6 para 3     |
| A6          | constantes nomeadas na classe: `DIAS_TOLERANCIA`, `DIAS_PRIMEIRA_FAIXA`, `VALOR_DIA_PRIMEIRA_FAIXA`, `VALOR_DIA_EXCEDENTE`, `MULTA_MAXIMA` |
| A7          | limite e prazo passaram a ser dados do próprio `PerfilUsuario` (`RegrasPerfil`), eliminando os dois dicionários    |
| A8          | validação de perfil centralizada em `_validar_perfil`                                                             |
| A9          | cálculo das faixas extraído para `_multa_sem_teto`; `calcular_multa` ficou só com validação, tolerância e teto     |

Critério de segurança: os 38 testes foram mantidos sem alteração de comportamento (nos testes, só renomeei
variáveis locais para respeitar o limite de 79 colunas e acrescentei o comentário de `disable`).

## 3. Comparativo final

| Métrica                                         | Antes (`7d8527d`)   | Depois (`6dac14d`)  |
| ----------------------------------------------- | ------------------- | ------------------- |
| pylint (nota)                                   | 8,02/10             | **10,00/10**        |
| pylint (mensagens)                              | 45                  | **0**               |
| flake8 (violações)                              | 9                   | **0**               |
| Complexidade ciclomática máxima em `src/`       | B (6)               | **A (3)**           |
| Complexidade ciclomática média em `src/`        | 2,86 (A)            | **1,77 (A)**        |
| Índice de manutenibilidade de `src/` (radon mi) | 47,95 (A)           | **67,00 (A)**       |
| Testes passando                                 | 38/38               | 38/38               |
| Cobertura de linhas / de ramos                  | 100% / 100% (16 ramos) | 100% / 100% (14 ramos) |

Notas:
- A média "antes" de `src/` foi calculada dos valores por bloco do radon (6, 6, 4, 1, 1, 1, 1 = 20 / 7). O número
  geral que o radon imprimiu na época (1,41) incluía os testes.
- Os 3 mutantes de `docs/02_cobertura_e_mutantes.md` foram executados antes da refatoração e **não foram
  reexecutados** depois dela.
- A média de complexidade subiu em relação à versão anterior de `src/` por haver mais blocos pequenos, mas o pior caso caiu pela metade.
