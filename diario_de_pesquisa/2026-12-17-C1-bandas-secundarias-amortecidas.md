# Diário — bandas secundárias amortecidas

**Data:** 17/12/2026  
**Trilha:** C1 — estrutura de ressonâncias.

## Motivação

Após verificar a convergência temporal e a localização dos picos secundários, testar se as ordens 2, 3 e 4 permanecem instáveis quando há amortecimento linear.

## Formulação

\[
\ddot q+2\gamma\dot q+[1+\epsilon\cos(\Omega t)]q=0,
\quad q=e^{-\gamma t}y,
\]
\[
\ddot y+[1-\gamma^2+\epsilon\cos(\Omega t)]y=0,
\quad \mu_q=\mu_y-\gamma.
\]

## Protocolo

- \(\epsilon\in\{0.20,0.30\}\).
- \(\gamma\in\{0.01,0.03,0.05\}\).
- Ordens \(n=2,3,4\).
- 1601 frequências por janela, 1024 subpassos por período.
- Instabilidade operacional quando \(\mu_q>10^{-6}\).
- Determinante da monodromia transformada verificado contra 1.

**Estado:** aguardando CI; resultados serão inseridos após auditoria dos logs.


## Auditoria da CI — execução 49775777722

Job `153345887628`: **completed / success**. Todos os passos passaram; os logs foram extraídos.

### Resultado observado

Para \(\epsilon=0.20\), nenhuma instabilidade amortecida foi detectada nas ordens 2, 3 e 4 para \(\gamma=0.01,0.03,0.05\).

Para \(\epsilon=0.30\):
- \(\gamma=0.01\): ordem 2 instável, com \(\mu_{q,max}=0.001275804\) e intervalo amostrado [0.98735, 0.99755]; ordens 3 e 4 estáveis na janela.
- \(\gamma=0.03\) e \(0.05\): ordens 2, 3 e 4 estáveis nas janelas examinadas.

Todos os determinantes da monodromia transformada ficaram a menos de \(1.6\times10^{-14}\) de 1.

### Interpretação limitada

Os dados sustentam supressão das bandas secundárias testadas pelo amortecimento. Não demonstram que a ordem 2 seja universalmente a última a sobreviver, nem localizam limiares contínuos. A busca foi feita em janelas finitas e em duas amplitudes.

**Homologado:** cálculo de \(\mu_q\), estabilidade/instabilidade nas grades e verificação do determinante.  
**Em aberto:** curvas limiares \(\epsilon_c(\gamma,n)\), convergência das fronteiras e comportamento fora das janelas.

As execuções 49758739426 e 49758757994 da antiga Etapa 308 terminaram como canceladas. Não há resultados homologáveis delas.
