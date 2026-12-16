# Diário — expansão de frequência: correção metodológica

**Data:** 16/12/2026

A primeira expansão espectral Fourier–Hill falhou na CI [49804757735](https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49804757735). O autovalor de Hill selecionado tornou-se complexo em pontos externos à janela estreita, tornando inválido forçar ali a parametrização real nu=1-i sigma. A falha não foi apagada.

A estratégia foi corrigida: o crescimento líquido será calculado pela matriz de monodromia amortecida integrada diretamente, usando o raio espectral dos multiplicadores. Isso evita presumir que o ramo antiperiódico real continue válido fora do domínio em que foi auditado. A identidade de Liouville permanece como controle.

**Estado:** verificador revisado e CI pendente.

- [Modelo revisado](../modelo/C1-expansao-dominio-frequencia-fourier-hill-gamma003.md)
- [Verificador](../verificadores/C1_expansao_dominio_frequencia_fourier_hill_gamma003.py)
