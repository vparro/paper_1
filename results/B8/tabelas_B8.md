# Artigo 1: resultados finais do B8 (corte dez/2021, custo P1b, λ_KM = 0,1)

Fonte: `B8_a1_20261125.zip` (1.030 tarefas). Análise: `anaB8.py`. Todos os números são agregados (S60 em pontos percentuais).

Variante principal `gw`: réplicas com KM de referência gerado por Greenwood (KMREF=greenwood) e resíduos centrados.

## Tabela 1. S60 por estádio, IC 95% (bootstrap percentil, 500 réplicas) e distância ao KM

| Câncer | EC | S60 | IC 95% | DP boot | S60 − KM |
|---|---|---|---|---|---|
| Colorretal | 1 | 70,2 | 69,3–71,3 | 0,5 | -1,1 |
| Colorretal | 2 | 64,2 | 63,8–65,4 | 0,4 | -0,6 |
| Colorretal | 3 | 52,2 | 51,5–53,0 | 0,4 | 0,3 |
| Colorretal | 4 | 10,2 | 9,8–10,9 | 0,3 | -0,0 |
| Colo do útero | 1 | 82,3 | 80,3–82,3 | 0,5 | 0,8 |
| Colo do útero | 2 | 57,0 | 56,6–59,1 | 0,6 | 0,1 |
| Colo do útero | 3 | 36,8 | 37,1–39,2 | 0,5 | -0,9 |
| Colo do útero | 4 | 12,1 | 11,1–13,3 | 0,6 | -0,7 |
| Mama | 1 | 90,6 | 90,3–91,1 | 0,2 | -0,0 |
| Mama | 2 | 81,6 | 81,3–82,2 | 0,2 | -0,6 |
| Mama | 3 | 58,2 | 57,8–59,3 | 0,4 | -1,3 |
| Mama | 4 | 20,9 | 19,6–21,1 | 0,4 | 0,7 |
| Próstata | 1 | 80,9 | 80,1–82,1 | 0,5 | 0,2 |
| Próstata | 2 | 81,6 | 81,5–82,3 | 0,2 | -0,5 |
| Próstata | 3 | 79,0 | 78,7–80,2 | 0,4 | -0,6 |
| Próstata | 4 | 41,3 | 40,0–41,8 | 0,5 | 0,4 |
| Pulmão | 1 | 38,9 | 37,4–40,9 | 0,9 | -1,7 |
| Pulmão | 2 | 25,2 | 23,8–27,6 | 1,0 | 0,1 |
| Pulmão | 3 | 9,0 | 8,6–9,8 | 0,3 | 0,1 |
| Pulmão | 4 | 2,8 | 2,7–3,1 | 0,1 | 0,1 |

## Tabela 2. Recuperação sintética: viés (50 réplicas) e cobertura do IC 95% (100 réplicas × bootstrap interno)

| Câncer | EC | Viés gw | Viés z-score | Viés paramétrico | Cobertura percentil gw | Cobertura básica gw | Largura mediana |
|---|---|---|---|---|---|---|---|
| Colorretal | 1 | -0,1 | -0,0 | -0,1 | 93% | 94% | 2,1 |
| Colorretal | 2 | 0,0 | 0,1 | 0,0 | 93% | 95% | 1,4 |
| Colorretal | 3 | 0,0 | 0,1 | 0,1 | 96% | 96% | 1,5 |
| Colorretal | 4 | -0,0 | -0,0 | 0,0 | 86% | 97% | 0,9 |
| Colo do útero | 1 | -0,3 | -0,2 | -0,2 | 86% | 89% | 1,9 |
| Colo do útero | 2 | -0,1 | -0,0 | 0,1 | 95% | 91% | 2,4 |
| Colo do útero | 3 | -0,1 | -0,1 | -0,0 | 93% | 95% | 2,0 |
| Colo do útero | 4 | -0,1 | -0,0 | -0,0 | 89% | 93% | 2,0 |
| Mama | 1 | -0,3 | -0,3 | -0,3 | 71% | 71% | 0,8 |
| Mama | 2 | 0,1 | 0,2 | 0,2 | 91% | 76% | 0,8 |
| Mama | 3 | -0,0 | 0,0 | -0,0 | 94% | 94% | 1,3 |
| Mama | 4 | -0,1 | -0,1 | -0,1 | 90% | 93% | 1,5 |
| Próstata | 1 | -0,1 | -0,0 | 0,1 | 94% | 90% | 1,9 |
| Próstata | 2 | -0,1 | -0,1 | -0,0 | 95% | 82% | 0,8 |
| Próstata | 3 | -0,0 | 0,0 | -0,0 | 93% | 97% | 1,4 |
| Próstata | 4 | -0,1 | -0,0 | -0,1 | 88% | 89% | 1,8 |
| Pulmão | 1 | -0,2 | -0,1 | -0,0 | 91% | 88% | 3,6 |
| Pulmão | 2 | -0,3 | -0,2 | -0,0 | 94% | 88% | 3,7 |
| Pulmão | 3 | -0,0 | -0,0 | -0,0 | 97% | 93% | 1,2 |
| Pulmão | 4 | -0,0 | -0,0 | -0,0 | 94% | 95% | 0,5 |

Cobertura com z-score e paramétrico: 30 réplicas cada (ver JSON). Médias sobre as 20 células: percentil gw 91%, z-score 92%, paramétrico 88%.

## Tabela 3. Sensibilidades estruturais: diferença de S60 em relação à principal (pontos)

| Câncer | EC | Progressão direta (PROG=direto) | Censura em DTULTINFO (KM ultinfo) |
|---|---|---|---|
| Colorretal | 1 | -0,5 | -1,3 |
| Colorretal | 2 | 0,2 | -0,9 |
| Colorretal | 3 | -0,0 | -1,2 |
| Colorretal | 4 | 0,0 | -0,6 |
| Colo do útero | 1 | -0,3 | -1,1 |
| Colo do útero | 2 | -0,6 | -1,3 |
| Colo do útero | 3 | 0,3 | -1,2 |
| Colo do útero | 4 | -0,2 | -0,9 |
| Mama | 1 | -0,0 | -0,5 |
| Mama | 2 | 0,2 | -0,9 |
| Mama | 3 | -0,0 | -1,3 |
| Mama | 4 | -0,0 | -1,0 |
| Próstata | 1 | -0,1 | -1,0 |
| Próstata | 2 | 0,0 | -0,5 |
| Próstata | 3 | 0,0 | -0,6 |
| Próstata | 4 | 0,0 | -0,8 |
| Pulmão | 1 | -0,8 | -1,1 |
| Pulmão | 2 | 0,8 | -1,0 |
| Pulmão | 3 | -0,1 | -0,8 |
| Pulmão | 4 | -0,0 | -0,5 |

## Tabela 4. Validação fora da amostra (óbitos, WAPE mediano em %, janelas móveis)

Modelo com progressão direta (`dir`) e com KM ultinfo (`ult`); referências: persistência e deconvolução.

| Câncer | Horizonte | Modelo (dir) | Modelo (ult) | Persistência | Deconvolução | Janelas |
|---|---|---|---|---|---|---|
| Colorretal | 12 m | 8,9 | 8,7 | 12,0 | 9,1 | 42 |
| Colorretal | 36 m | 8,3 | 8,0 | 18,5 | 9,4 | 37 |
| Colorretal | 60 m | 8,5 | 8,1 | 24,2 | 10,2 | 32 |
| Colo do útero | 12 m | 13,4 | 13,4 | 17,7 | 13,5 | 42 |
| Colo do útero | 36 m | 13,1 | 13,3 | 18,6 | 12,9 | 37 |
| Colo do útero | 60 m | 13,7 | 13,7 | 21,7 | 14,7 | 32 |
| Mama | 12 m | 10,3 | 10,3 | 11,8 | 9,3 | 42 |
| Mama | 36 m | 10,5 | 11,0 | 15,1 | 9,7 | 37 |
| Mama | 60 m | 11,7 | 11,4 | 22,5 | 10,7 | 32 |
| Próstata | 12 m | 11,1 | 11,3 | 14,6 | 11,0 | 42 |
| Próstata | 36 m | 11,3 | 11,4 | 23,2 | 11,0 | 37 |
| Próstata | 60 m | 11,3 | 12,4 | 34,0 | 11,0 | 32 |
| Pulmão | 12 m | 8,3 | 8,3 | 10,7 | 8,7 | 42 |
| Pulmão | 36 m | 8,3 | 8,3 | 12,2 | 8,4 | 37 |
| Pulmão | 60 m | 8,0 | 7,9 | 14,8 | 8,5 | 32 |
