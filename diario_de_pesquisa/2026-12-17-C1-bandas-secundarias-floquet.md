# Diário — busca de bandas secundárias de Floquet

**Data:** 17/12/2026  
**Trilha:** C1 — estrutura de ressonâncias.

## Questão

Além da primeira língua próxima de \(\Omega=2\omega_0\), quais línguas secundárias aparecem no oscilador com modulação harmônica?

## Protocolo

Varredura de \(\Omega\) em torno de \(2\omega_0/n\), para \(n=1,2,3,4\), com amplitudes \(\epsilon=0.20,0.30\). Para cada janela: 1601 frequências, 512 subpassos por período e limiar operacional \(\mu>10^{-6}\). Registrar expoente máximo, amostras instáveis e erro do determinante da monodromia.

## Cautela

As bandas de ordem superior podem ser muito estreitas. Ausência de amostras acima do limiar não prova ausência da banda: pode refletir resolução insuficiente ou limiar escolhido. As bordas discretas não são bordas analíticas.

**Estado:** aguardando CI e auditoria dos logs.
