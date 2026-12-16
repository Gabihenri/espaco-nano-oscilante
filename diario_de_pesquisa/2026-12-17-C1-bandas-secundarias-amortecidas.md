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
