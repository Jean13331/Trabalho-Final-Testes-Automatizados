# Documentação dos Casos de Teste

Elaborada **a partir da especificação** (RF01 e RF02), antes de qualquer código de teste ou de produção.
Técnicas: Partição de Equivalência (PE) e Análise do Valor Limite (BVA).

Convenções: `CT-RF01-xx` / `CT-RF02-xx` identificam os casos; cada teste automatizado cita o ID que cobre.

## 1. Entradas do sistema

| Método (RF)                                                              | Entradas                                                                                  | Saída / efeito                        |
| ------------------------------------------------------------------------ | ----------------------------------------------------------------------------------------- | ------------------------------------- |
| `validar_emprestimo` (RF01)                                              | `perfil`, `livros_atuais`, `livros_solicitados`, `possui_pendencias`                      | prazo em dias **ou** exceção          |
| `calcular_multa` (RF02)                                                  | `dias_atraso`, `perfil`                                                                   | multa em R$ **ou** exceção            |

Tabela do perfil (RF01):

| Perfil        | Limite simultâneo | Prazo   |
| ------------- | ----------------- | ------- |
| Graduação     | 3                 | 15 dias |
| Pós-Graduação | 5                 | 30 dias |
| Professor     | 10                | 45 dias |

## 2. Partição de Equivalência

### 2.1 RF01 — `validar_emprestimo`

| ID    | Entrada               | Classe                                   | Tipo     | Resultado esperado                                  |
| ----- | --------------------- | ---------------------------------------- | -------- | --------------------------------------------------- |
| EC01  | `perfil`              | Graduação                                | válida   | aceita; prazo 15                                    |
| EC02  | `perfil`              | Pós-Graduação                            | válida   | aceita; prazo 30                                    |
| EC03  | `perfil`              | Professor                                | válida   | aceita; prazo 45                                    |
| EC04  | `perfil`              | nulo                                     | inválida | `ValueError`                                        |
| EC05  | `perfil`              | desconhecido (fora dos 3 perfis)         | inválida | `ValueError`                                        |
| EC06  | `livros_atuais`       | inteiro ≥ 0                              | válida   | segue para as demais regras                         |
| EC07  | `livros_atuais`       | inteiro < 0                              | inválida | `ValueError`                                        |
| EC08  | `livros_solicitados`  | inteiro ≥ 1                              | válida   | segue para as demais regras                         |
| EC09  | `livros_solicitados`  | inteiro ≤ 0                              | inválida | `ValueError`                                        |
| EC10  | `possui_pendencias`   | falso                                    | válida   | segue para a regra de limite                        |
| EC11  | `possui_pendencias`   | verdadeiro                               | válida   | empréstimo recusado (exceção de regra de negócio)   |
| EC12  | atuais + solicitados  | ≤ limite do perfil                       | válida   | empréstimo aprovado                                 |
| EC13  | atuais + solicitados  | > limite do perfil                       | válida   | empréstimo recusado (exceção de regra de negócio)   |

Observação: EC11 e EC13 são entradas **válidas** que violam uma regra de negócio; a exceção é de regra, não de entrada inválida.
Hipótese adotada (a especificação diz apenas "quantidade de livros inválida"): `livros_solicitados` deve ser ≥ 1, pois solicitar zero livros não é um empréstimo.

### 2.2 RF02 — `calcular_multa`

| ID    | Entrada        | Classe                    | Tipo     | Resultado esperado                         |
| ----- | -------------- | ------------------------- | -------- | ------------------------------------------ |
| EC14  | `dias_atraso`  | < 0                       | inválida | `ValueError`                               |
| EC15  | `dias_atraso`  | 0 a 3                     | válida   | R$ 0,00 (isenção)                          |
| EC16  | `dias_atraso`  | 4 a 10                    | válida   | R$ 2,50 × dias                             |
| EC17  | `dias_atraso`  | 11 a 34                   | válida   | R$ 25,00 + R$ 5,00 × (dias − 10), < teto   |
| EC18  | `dias_atraso`  | ≥ 35                      | válida   | R$ 150,00 (teto)                           |
| EC19  | `perfil`       | Graduação / Pós / Professor | válida | multa calculada                            |
| EC20  | `perfil`       | nulo                      | inválida | `ValueError`                               |
| EC21  | `perfil`       | desconhecido              | inválida | `ValueError`                               |

O ponto de 35 dias vem de: 10 × 2,50 + (d − 10) × 5,00 = 150,00 ⇒ d = 35.

## 3. Análise do Valor Limite (BVA)

### 3.1 RF02 — dias de atraso

| Valor | Fronteira                         | Esperado     | Caso          |
| ----- | --------------------------------- | ------------ | ------------- |
| −1    | logo abaixo do mínimo válido      | `ValueError` | CT-RF02-01    |
| 0     | mínimo válido / início da isenção | R$ 0,00      | CT-RF02-02    |
| 1     | primeiro dia de atraso            | R$ 0,00      | CT-RF02-03    |
| 3     | último dia de isenção             | R$ 0,00      | CT-RF02-04    |
| 4     | primeiro dia cobrado (4 × 2,50)   | R$ 10,00     | CT-RF02-05    |
| 5     | logo acima da fronteira           | R$ 12,50     | CT-RF02-06    |
| 10    | último dia da faixa de R$ 2,50    | R$ 25,00     | CT-RF02-07    |
| 11    | primeiro dia excedente (25 + 5)   | R$ 30,00     | CT-RF02-08    |
| 12    | logo acima da fronteira           | R$ 35,00     | CT-RF02-09    |
| 34    | último dia abaixo do teto         | R$ 145,00    | CT-RF02-10    |
| 35    | ponto exato em que atinge o teto  | R$ 150,00    | CT-RF02-11    |
| 36    | primeiro dia acima do teto        | R$ 150,00 (sem teto seria 155,00) | CT-RF02-12 |
| 10 000| valor muito alto                  | R$ 150,00    | CT-RF02-13    |

### 3.2 RF01 — limite de livros por perfil

Para cada perfil com limite *L*: soma = *L* − 1 (abaixo), *L* (no limite) e *L* + 1 (acima).

| Perfil        | L  | Soma L−1 | Soma L (aprova) | Soma L+1 (recusa) | Caso                          |
| ------------- | -- | -------- | --------------- | ----------------- | ----------------------------- |
| Graduação     | 3  | 2        | 3               | 4                 | CT-RF01-01 a CT-RF01-03       |
| Pós-Graduação | 5  | 4        | 5               | 6                 | CT-RF01-04 a CT-RF01-06       |
| Professor     | 10 | 9        | 10              | 11                | CT-RF01-07 a CT-RF01-09       |

Fronteiras de entrada: `livros_atuais` = −1 (inválido) e 0 (válido); `livros_solicitados` = 0 (inválido) e 1 (válido).

## 4. Casos de teste

### 4.1 RF02 — cálculo de multa

| ID          | Descrição                                   | Entradas (dias, perfil)       | Resultado esperado    | Técnica |
| ----------- | ------------------------------------------- | ----------------------------- | --------------------- | ------- |
| CT-RF02-01  | Dias negativos                              | (−1, Graduação)               | `ValueError`          | PE/BVA  |
| CT-RF02-02  | Zero dias de atraso                         | (0, Graduação)                | 0,00                  | BVA     |
| CT-RF02-03  | 1 dia de atraso                             | (1, Graduação)                | 0,00                  | BVA     |
| CT-RF02-04  | Último dia de tolerância                    | (3, Graduação)                | 0,00                  | BVA     |
| CT-RF02-05  | Primeiro dia cobrado                        | (4, Graduação)                | 10,00                 | BVA     |
| CT-RF02-06  | Dentro da faixa de R$ 2,50                  | (5, Graduação)                | 12,50                 | PE/BVA  |
| CT-RF02-07  | Último dia da faixa de R$ 2,50              | (10, Graduação)               | 25,00                 | BVA     |
| CT-RF02-08  | Primeiro dia da faixa de R$ 5,00            | (11, Graduação)               | 30,00                 | BVA     |
| CT-RF02-09  | Dentro da faixa excedente                   | (12, Graduação)               | 35,00                 | PE/BVA  |
| CT-RF02-10  | Último dia abaixo do teto                   | (34, Graduação)               | 145,00                | BVA     |
| CT-RF02-11  | Ponto exato do teto                         | (35, Graduação)               | 150,00                | BVA     |
| CT-RF02-12  | Primeiro dia acima do teto                  | (36, Graduação)               | 150,00                | BVA     |
| CT-RF02-13  | Atraso extremo                              | (10 000, Graduação)           | 150,00                | PE      |
| CT-RF02-14  | Perfil nulo                                 | (5, nulo)                     | `ValueError`          | PE      |
| CT-RF02-15  | Perfil desconhecido                         | (5, desconhecido)             | `ValueError`          | PE      |
| CT-RF02-16  | Mesma multa para cada perfil válido         | (5, cada perfil)              | 12,50 em todos        | PE      |
| CT-RF02-17  | Perfil inválido com 0 dias de atraso        | (0, nulo)                     | `ValueError`          | PE      |
| CT-RF02-18  | Valor monetário com 2 casas decimais        | (5, Pós-Graduação)            | `Decimal` `12.50`     | PE      |

### 4.2 RF01 — elegibilidade e prazo

Notação: (perfil, atuais, solicitados, pendência).

| ID          | Descrição                                   | Entradas                         | Resultado esperado                     | Técnica |
| ----------- | ------------------------------------------- | -------------------------------- | -------------------------------------- | ------- |
| CT-RF01-01  | Graduação abaixo do limite                  | (Grad, 1, 1, não)                | prazo 15                               | BVA     |
| CT-RF01-02  | Graduação no limite                         | (Grad, 0, 3), (Grad, 2, 1)       | prazo 15                               | BVA     |
| CT-RF01-03  | Graduação acima do limite                   | (Grad, 0, 4), (Grad, 3, 1)       | exceção de limite                      | BVA     |
| CT-RF01-04  | Pós abaixo do limite                        | (Pós, 2, 2, não)                 | prazo 30                               | BVA     |
| CT-RF01-05  | Pós no limite                               | (Pós, 0, 5), (Pós, 4, 1)         | prazo 30                               | BVA     |
| CT-RF01-06  | Pós acima do limite                         | (Pós, 0, 6), (Pós, 5, 1)         | exceção de limite                      | BVA     |
| CT-RF01-07  | Professor abaixo do limite                  | (Prof, 5, 4, não)                | prazo 45                               | BVA     |
| CT-RF01-08  | Professor no limite                         | (Prof, 0, 10), (Prof, 9, 1)      | prazo 45                               | BVA     |
| CT-RF01-09  | Professor acima do limite                   | (Prof, 0, 11), (Prof, 10, 1)     | exceção de limite                      | BVA     |
| CT-RF01-10  | Pendência bloqueia cada perfil              | (cada perfil, 0, 1, sim)         | exceção de pendência                   | PE      |
| CT-RF01-11  | Pendência prevalece sobre o limite          | (Grad, 3, 5, sim)                | exceção de pendência                   | PE      |
| CT-RF01-12  | Exceções de regra têm tipo comum            | CT-RF01-03 e CT-RF01-10          | ambas são `RegraNegocioError`          | PE      |
| CT-RF01-13  | Perfil nulo                                 | (nulo, 0, 1, não)                | `ValueError`                           | PE      |
| CT-RF01-14  | Perfil desconhecido                         | (desconhecido, 0, 1, não)        | `ValueError`                           | PE      |
| CT-RF01-15  | Livros atuais negativos                     | (Grad, −1, 1, não)               | `ValueError`                           | PE/BVA  |
| CT-RF01-16  | Livros solicitados zero                     | (Grad, 0, 0, não)                | `ValueError`                           | PE/BVA  |
| CT-RF01-17  | Livros solicitados negativos                | (Grad, 0, −1, não)               | `ValueError`                           | PE      |
| CT-RF01-18  | Entrada inválida prevalece sobre pendência  | (Grad, −1, 1, sim)               | `ValueError`                           | PE      |
| CT-RF01-19  | Mínimos válidos aprovados                   | (Grad, 0, 1, não)                | prazo 15                               | BVA     |

## 5. Rastreabilidade (classe → caso)

| Classe          | Casos                                            |
| --------------- | ------------------------------------------------ |
| EC01–EC03       | CT-RF01-01, 04, 07                               |
| EC04–EC05       | CT-RF01-13, 14                                   |
| EC06–EC07       | CT-RF01-19, 15                                   |
| EC08–EC09       | CT-RF01-19, 16, 17                               |
| EC10–EC11       | CT-RF01-01, 10, 11                               |
| EC12–EC13       | CT-RF01-02, 03, 05, 06, 08, 09                   |
| EC14            | CT-RF02-01                                       |
| EC15–EC18       | CT-RF02-02..13                                   |
| EC19–EC21       | CT-RF02-16, 14, 15, 17                           |
