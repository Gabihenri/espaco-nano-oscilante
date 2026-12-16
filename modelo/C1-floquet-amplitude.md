# C1 — dependência da banda de Floquet com a amplitude

**Escopo:** oscilador linear periódico de teste. A equação não foi derivada do modelo cosmológico.

## 1. Sistema

\[
\ddot q+[\omega_0^2+\epsilon\cos(\Omega t)]q=0,
\qquad \omega_0=1.
\]
A matriz de monodromia em um período fornece os multiplicadores de Floquet e o expoente \(\mu\). A região instável é definida numericamente por \(\mu>10^{-4}\).

## 2. Previsão perturbativa

Próximo à ressonância primária, para modulação fraca, a aproximação de primeira ordem prevê:
\[
\Delta\Omega\sim\epsilon/\omega_0,
\qquad
\mu_{\max}\sim\frac{\epsilon}{4\omega_0}.
\]
Para \(\omega_0=1\), isso sugere largura aproximadamente proporcional a \(\epsilon\) e crescimento máximo aproximadamente \(\epsilon/4\). As relações são assintóticas e dependem da convenção de amplitude e da definição operacional das bordas.

## 3. Protocolo

O script `verificadores/C1_floquet_amplitude.py` executa:
- \(\epsilon\in\{0.05,0.10,0.20,0.30\}\);
- 121 valores de \(\Omega\) no intervalo [1.70, 2.30];
- 1024 subpassos por período;
- cálculo da largura da banda por interpolação linear no limiar \(\mu=10^{-4}\);
- verificação de determinante unitário, pico próximo de \(2\omega_0\), crescimento monotônico de largura e pico com \(\epsilon\);
- teste de escala de primeira ordem no regime mais fraco.

A integração usa propagadores exatos do oscilador com coeficiente congelado no ponto médio. A convergência com o passo deve ser considerada ao interpretar precisão das bordas.

## 4. Estado epistemológico

**PREVISÃO PERTURBATIVA:** largura e expoente máximos crescem linearmente com \(\epsilon\) na primeira aproximação.

**EM TESTE:** varredura numérica e tendência para quatro amplitudes.

**EM ABERTO:** convergência de malha refinada, correções de ordem superior, modulação derivada do Espaço Nano-Oscilante, expansão FLRW, saturação não linear e retroação gravitacional.

Um resultado positivo valida a tendência no oscilador de teste, não a presença de ressonância no universo descrito pelo projeto.
