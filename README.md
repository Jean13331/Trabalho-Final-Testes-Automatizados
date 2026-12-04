# Trabalho-Final-Testes-Automatizados

Módulo de regras de negócio `CalculadoraEmprestimo` para uma biblioteca universitária
(Python 3, sem dependências para rodar os testes).

- **RF01** `validar_emprestimo(perfil, livros_atuais, livros_solicitados, possui_pendencias)`:
  limite de livros e prazo por perfil (Graduação 3/15 dias, Pós 5/30, Professor 10/45) e bloqueio por pendência.
- **RF02** `calcular_multa(dias_atraso, perfil)`: isenção até 3 dias, R$ 2,50/dia de 4 a 10 dias,
  R$ 5,00/dia excedente acima de 10 dias e teto de R$ 150,00 (atingido em 35 dias).
- Entradas inválidas lançam `ValueError`; violações de regra lançam `PendenciaFinanceiraError` ou
  `LimiteEmprestimosExcedidoError` (ambas herdam de `RegraNegocioError`).

## Estrutura

```
src/calculadora_emprestimo.py   # código de produção
tests/test_emprestimo.py        # testes do RF01 (AAA)
tests/test_multa.py             # testes do RF02 (AAA)
docs/01_casos_de_teste.md       # partição de equivalência e valor limite
docs/02_cobertura_e_mutantes.md # cobertura de linhas/ramos e 3 mutantes
docs/03_analise_estatica.md     # pylint/radon/flake8, antes e depois da refatoração
```

## Como executar

```
python -m unittest discover -s tests -t . -v

pip install coverage pylint radon flake8
python -m coverage run --branch --source=src -m unittest discover -s tests -t .
python -m coverage report -m
python -m pylint src tests
python -m radon cc src -s -a
python -m flake8 src tests
```

## Resultados

| Item                                     | Resultado                                            |
| ---------------------------------------- | ---------------------------------------------------- |
| Testes                                   | 38 passando                                          |
| Cobertura de linhas / de ramos           | 100% / 100%                                          |
| Mutantes mortos                          | 3 de 3                                               |
| pylint (antes → depois da refatoração)   | 8,02 → 10,00                                         |
| flake8 (antes → depois)                  | 9 violações → 0                                      |
| Complexidade ciclomática máxima          | B (6) → A (3)                                        |

## Histórico TDD

O histórico de commits mostra o ciclo incremental: `docs` (casos de teste) → pares `test(red)` / `feat(green)`
por fatia de requisito (RF02 faixas, RF02 teto, RF02 entradas, RF01 limite, RF01 pendência) → relatório de
cobertura e mutantes → análise estática → `refactor`. Para ver: `git log --oneline`.
