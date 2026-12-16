# 2026-12-16 — diagnóstico ponto a ponto do discriminante e da neutralidade de Floquet C1

## Pergunta
Na janela local já usada para rastrear os dois multiplicadores, qual ramo controla o expoente líquido e onde a grade detecta cruzamentos neutros?

## Protocolo
- cinco amplitudes já auditadas;
- 81 frequências uniformes em [0,63808; 0,63817];
- integração da matriz de monodromia amortecida por DOP853, com os mesmos parâmetros temporais do rastreamento anterior;
- cálculo ponto a ponto do discriminante, dos módulos dos dois multiplicadores e do expoente dominante μ = log(ρ(M))/T;
- detecção de brackets de mudança de sinal de μ na grade;
- controle de Liouville para o determinante.

## Estado
Verificador e workflow foram adicionados à branch main:
- `verificadores/C1_diagnostico_discriminante_neutralidade_gamma003.py`
- `.github/workflows/C1-diagnostico-discriminante-neutralidade-gamma003.yml`

Commits:
- verificador: `a529c46fb94bc03e8f8157686b7fd4ca35b27d2e`
- workflow: `488686fcb185b0e550927657c60e79a9c888d77c`

Na consulta inicial após os commits, a API não retornou execução de CI associada. Portanto, este teste permanece **pendente de execução e homologação**. Nenhum resultado numérico é antecipado.

## Limitações previstas
A detecção por mudança de sinal encontra apenas brackets visíveis na grade; tangências, raízes múltiplas ou intervalos muito estreitos podem escapar. Uma vez obtidos os brackets, será necessário refiná-los por bisseção e testar convergência com malha e tolerâncias temporais mais finas. A identidade do ramo dominante também deve ser comparada com o rastreamento contínuo já aprovado.

## Próximo passo
Executar a CI; se aprovada, registrar os brackets e refinar cada fronteira neutra individualmente. Se não houver execução automática, disparar o workflow manualmente pela interface do GitHub.


## Adendo — correção de caso de borda
Na revisão estática, a rotina de brackets foi explicitada para registrar zeros exatos de μ na grade como raízes isoladas, além das mudanças de sinal. Correção no commit `8601a55610af192de83ae16ab3344795cebb61a7`. A CI continua sem execução retornada pela integração; não há resultados numéricos homologados para esta etapa.
