# Sensibilidade implícita das fronteiras C1 pela função de traço (γ = 0,03)

**Data:** 16/12/2026  
**Estado:** protocolo e verificador registrados; CI ainda não localizada/disparada. Nenhum resultado numérico desta etapa está homologado.

## Motivação

Após a validação cruzada das dez raízes antiperiódicas, a próxima questão é comparar as inclinações secantes das fronteiras com a derivada implícita da condição de traço. Define-se
[
F(\varepsilon,\Omega)=\operatorname{tr}M_q(T;\varepsilon,\Omega)+1+e^{-2\gamma T},
\qquad T=2\pi/\Omega.
]
Se \(F=0\) define localmente uma fronteira diferenciável e \(F_\Omega\ne0\), então
[
\frac{d\Omega}{d\varepsilon}=-\frac{F_\varepsilon}{F_\Omega}.
]
A hipótese de diferenciabilidade e a não degenerescência devem ser avaliadas numericamente; não são presumidas.

## Protocolo computacional

O verificador `verificadores/C1_sensibilidade_implicita_traco_gamma003.py` integra a monodromia amortecida por DOP853 e estima as derivadas parciais por diferenças centrais. Usa três pares de passos:
- \(h_\varepsilon=2\times10^{-8},10^{-8},5\times10^{-9}\);
- \(h_\Omega=2\times10^{-7},10^{-7},5\times10^{-8}\).

A avaliação é feita nas dez raízes refinadas (duas fronteiras em cada uma das cinco amplitudes). O teste verifica Liouville, evita divisão por \(F_\Omega\) muito pequeno e exige dispersão relativa limitada entre as três estimativas da inclinação. As inclinações são comparadas às secantes entre as amplitudes vizinhas, sem tratá-las como derivadas exatas.

## Estado da execução

Os arquivos do verificador e do workflow foram gravados na branch `main`:
- `verificadores/C1_sensibilidade_implicita_traco_gamma003.py`;
- `.github/workflows/C1-sensibilidade-implicita-traco-gamma003.yml`.

As consultas aos runs associados aos commits dos dois arquivos não retornaram uma execução do workflow. Portanto, a etapa permanece **pendente de CI**. Não há resultados numéricos aprovados nem conclusão sobre convergência das derivadas.

## Limitações e critérios de interpretação

- Diferenças finitas podem amplificar erro de integração e erro de arredondamento, sobretudo para passos pequenos.
- Convergência entre três passos é um diagnóstico, não uma prova de derivabilidade.
- Concordância com secantes em cinco amplitudes sustenta apenas consistência local na amostra.
- Mesmo com CI aprovada, a análise não estabelece completude global da fronteira nem uma lei física universal.

## Próxima ação

Disparar ou localizar a execução do workflow, inspecionar integralmente seus logs e, se necessário, ajustar passos/tolerâncias antes de homologar qualquer inclinação.
