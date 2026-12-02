"""Pacote B8 (24/11/2026) do Artigo 1. Todas as variantes usam a funcao de custo P1b com lambda_KM = 0,1, tabelas ate
dez/2021 sem censura, estimacao nos 264 meses e blocos de 12 meses. Saidas em resultados_B/b8_<variante>/.
Variantes:
  gw        KM das replicas = KM-base + ruido de Greenwood (KMREF=greenwood), gerador centrado      [PRINCIPAL; refaz o B7]
  gw_z      idem, gerador z-score (residuos divididos pelo desvio natural do mes)                 [sensibilidade]
  gw_par    idem, Monte Carlo parametrico (obitos binomial negativa, incrementos normais)          [sensibilidade]
  dir       progressao direta z_k -> z4 (metastase), KMREF=greenwood                              [estrutura alternativa]
  ult       KM com censura na DTULTINFO (orientacao da FOSP), KMREF=greenwood                     [censura alternativa]
B8_etapaA_S repete as 15 tarefas da regra de remissao S do B6 que nao voltaram."""
import os
CAN = ['colo', 'colo_utero', 'mama', 'prost', 'pulm']
VAR = {'gw': 'KMREF=greenwood RESIDUO=centrado',
       'gw_z': 'KMREF=greenwood RESIDUO=zscore',
       'gw_par': 'KMREF=greenwood RESIDUO=parametrico',
       'dir': 'KMREF=greenwood RESIDUO=centrado PROG=direto',
       'ult': 'KMREF=greenwood RESIDUO=centrado KM_DIR=dados_km_ultinfo'}
B = {}
add = lambda b, l: B.setdefault(b, []).append(l)
def cmd(v, etapa, c, extra=''):
    s = f'resultados_B/b8_{v}'
    return (f'mkdir -p {s} && CUSTO=P1b LAMBDA_KM=0.1 REMISSAO=Q N_MESES=264 KEST=264 BLOCO_L=12 {VAR[v]} '
            f'python rodar.py {etapa} --cancer {c} --dados dados_2021_sem --saida {s} --remissao Q {extra}').strip()
for c in CAN:
    for v in VAR: add('B8_ajuste', cmd(v, 'ajuste', c, '--partidas 20'))
for c in CAN:
    for i in range(0, 500, 50): add('B8_boot', cmd('gw', 'bootstrap', c, f'--inicio {i} --n 50'))
    for v in ('gw_z', 'dir', 'ult'):
        for i in range(0, 200, 50): add('B8_boot', cmd(v, 'bootstrap', c, f'--inicio {i} --n 50'))
    for v in ('gw', 'gw_z', 'gw_par'):
        for i in (0, 25): add('B8_vies', cmd(v, 'vies', c, f"--cenario 'realista' --inicio {i} --n 25"))
    for v in ('dir', 'ult'):
        for j in (24, 36, 60, 96, 120): add('B8_validacao', cmd(v, 'validacao', c, f'--janela {j}'))
    for r in range(100): add('B8_cobertura', cmd('gw', 'cobertura', c, f'--serie {r} --B 200'))
    for v in ('gw_z', 'gw_par'):
        for r in range(30): add('B8_cobertura', cmd(v, 'cobertura', c, f'--serie {r} --B 200'))
for l in open('tarefas_B6_S.txt'):
    if l.strip(): add('B8_etapaA_S', l.strip())
os.makedirs('tarefas', exist_ok=True); tot = 0
for k, v in B.items():
    open(f'tarefas/{k}.txt', 'w').write('\n'.join(v) + '\n'); tot += len(v); print(f'{k:14s} {len(v):5d} tarefas')
print('total', tot)
