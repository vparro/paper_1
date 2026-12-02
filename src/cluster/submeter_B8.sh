#!/bin/bash
# Pacote B8 (24/11/2026) do Artigo 1.
# Uso: bash submeter_B8.sh                          (todos os blocos do B8)
#      bash submeter_B8.sh B8_ajuste B8_boot        (so os blocos indicados)
# O B8_ajuste roda primeiro; B8_boot, B8_vies, B8_validacao e B8_cobertura esperam por ele (afterok). B8_etapaA_S e independente.
set -e; mkdir -p logs resultados_B
python gera_tarefas_B8.py
BL=${*:-B8_ajuste B8_validacao B8_boot B8_vies B8_etapaA_S B8_cobertura}
sub() { n=$(grep -c . tarefas/$1.txt); sbatch --parsable $2 --export=ALL,BLOCO=$1 --job-name=a1_$1 --array=0-$((n-1))%${MAXSIM:-50} slurm/tarefa_B.sh; }
j8=""
if [[ " $BL " == *" B8_ajuste "* ]]; then j8=$(sub B8_ajuste); echo "B8_ajuste: job $j8"; fi
for b in $BL; do
  case $b in
    B8_ajuste) ;;
    B8_etapaA_S) echo "$b: job $(sub $b)";;
    *) if [ -n "$j8" ]; then echo "$b: job $(sub $b --dependency=afterok:$j8)"; else echo "$b: job $(sub $b)"; fi;;
  esac
done
