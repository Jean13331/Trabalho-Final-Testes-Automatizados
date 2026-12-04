# Cobertura de Código e Análise de Mutantes

Executado após a conclusão do ciclo TDD (38 testes passando).

## 1. Cobertura (coverage.py 7.18.0, com `--branch`)

Comando:

```
python -m coverage run --branch --source=src -m unittest discover -s tests -t .
python -m coverage report -m
```

Resultado:

```
Name                            Stmts   Miss Branch BrPart  Cover   Missing
---------------------------------------------------------------------------
src\__init__.py                     0      0      0      0   100%
src\calculadora_emprestimo.py      38      0     16      0   100%
---------------------------------------------------------------------------
TOTAL                              38      0     16      0   100%
```

| Métrica                              | Valor | Meta   |
| ------------------------------------ | ----- | ------ |
| Cobertura de instruções (linhas)     | 100%  | —      |
| Cobertura de ramos (decisões)        | 100% (16 de 16 ramos) | ≥ 90% |

Nenhum ramo ficou sem execução, portanto **não foram necessários testes complementares**.
Cobertura alta não prova qualidade dos testes; por isso a análise de mutantes abaixo.

## 2. Análise de mutantes (manual, um por vez)

Para cada mutante: alteração aplicada em `src/calculadora_emprestimo.py`, suíte completa executada
(`python -m unittest discover -s tests -t .`) e mutação revertida com `git checkout`.

| ID | Tipo de mutação                | Alteração                                                     | Resultado da suíte                              | Status   |
| -- | ------------------------------ | ------------------------------------------------------------- | ----------------------------------------------- | -------- |
| M1 | Operador relacional            | RF02: `dias_atraso <= 3` → `dias_atraso < 3`                  | 1 falha: `test_ct_rf02_04_tres_dias_ultimo_dia_de_tolerancia` (`7.50 != 0.00`) | **Morto** |
| M2 | Constante financeira           | RF02: teto `Decimal("150.00")` → `Decimal("155.00")`          | 2 falhas: `test_ct_rf02_12_...` e `test_ct_rf02_13_...` (`155.00 != 150.00`)   | **Morto** |
| M3 | Condição lógica (fronteira)    | RF01: `soma > limite` → `soma >= limite`                      | 3 erros: `test_ct_rf01_02`, `test_ct_rf01_05`, `test_ct_rf01_08` (aprovação no limite exato passou a ser recusada) | **Morto** |

**Escore de mutação: 3/3 = 100%.**

Por que cada um foi morto: M1 por CT-RF02-04 (BVA em 3 dias); M2 por CT-RF02-12/13 (36 dias e atraso extremo,
onde a multa sem teto passaria de R$ 150,00); M3 por CT-RF01-02/05/08 (BVA no limite exato de cada perfil).
Observação: M2 não é detectado por CT-RF02-11 (35 dias dá exatamente 150,00, abaixo de 155,00); é a presença
dos casos acima do teto que o mata.

Mutações revertidas ao final: `git status` limpo e suíte novamente com 38 testes passando.
