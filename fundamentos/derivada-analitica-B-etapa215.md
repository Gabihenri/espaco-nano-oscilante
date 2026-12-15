# Derivada analítica de B e resíduo ADM–ação — Etapa 215

## 1. Estado de partida

HEAD \`0664fad293f0667ce9b7c62efef74b97c764ca13\`; CI da Etapa 214 \`49668041465\` concluída com sucesso. A comparação corrigida deixou discrepâncias de 0.9840739% (90°) e 0.5870830% (45°).

## 2. Derivação temporal independente

Para cada modo escalar de módulo \(k\), as restrições lineares fornecem:
\[
\alpha=\frac{\kappa\dot{\bar\phi}}{2H}Q,\qquad
\chi=\frac{\kappa a^2}{2Hk^2}
(\dot{\bar\phi}\dot Q+V_\phi Q+2V\alpha).
\]
Usando a equação linear de \(Q\),
\[
\ddot Q=-3H\dot Q-(k^2/a^2+M_Q^2)Q,
\]
e \(\dot V=V_\phi\dot{\bar\phi}\), \(\dot V_\phi=V_{\phi\phi}\dot{\bar\phi}\), derivamos:
\[
\dot\alpha=\frac{\kappa}{2}\left[
\left(\frac{\ddot{\bar\phi}}H-\frac{\dot{\bar\phi}\dot H}{H^2}\right)Q
+\frac{\dot{\bar\phi}}H\dot Q\right],
\]
\[
F=\dot{\bar\phi}\dot Q+V_\phi Q+2V\alpha,
\]
\[
\dot F=\ddot{\bar\phi}\dot Q+\dot{\bar\phi}\ddot Q
+V_{\phi\phi}\dot{\bar\phi}Q+V_\phi\dot Q
+2V_\phi\dot{\bar\phi}\alpha+2V\dot\alpha,
\]
\[
\dot\chi=\frac{\kappa a^2}{2Hk^2}
\left[\dot F+(2H-\dot H/H)F\right].
\]

## 3. Derivada de B

Na convenção de polarização desta investigação, \(G_{ij,\mathbf g}=e_{ij}/2\) e \(T=G/2=e/4\). Para cada tripla de Fourier que satisfaz \(\mathbf g+\mathbf r+\mathbf s=0\):
\[
B=-\frac{a^3}{\kappa}\alpha_{\mathbf r}
\operatorname{tr}(T_{\mathbf g}S_{\mathbf s}),\qquad
S_{\mathbf s}=\frac{s_is_j}{a^2}\chi_{\mathbf s}.
\]
Como \(T\) e os vetores de onda são constantes:
\[
\dot B=-\frac{a^3}{\kappa}
\left[(3H\alpha+\dot\alpha)\operatorname{tr}(TS)
+\alpha\operatorname{tr}(T\dot S)\right],
\]
\[
\dot S_{\mathbf s}=\frac{s_is_j}{a^2}
(\dot\chi_{\mathbf s}-2H\chi_{\mathbf s}).
\]
A fonte variacional é avaliada por \(8\kappa a^{-3}(A-\dot B)\), sem spline para a derivada de \(B\).

## 4. Verificações

O verificador:
- compara \(\dot B\) analítico com uma derivada de cinco pontos, em um tempo interior;
- recalcula a discrepância instantânea ADM–ação nas tríades de 90° e 45°;
- compara a derivada analítica com a spline usada na Etapa 214;
- não impõe igualdade entre as formulações.

## 5. Escopo e cautelas

O cálculo continua no fundo FLRW fixo, com modos escalares clássicos, setor planar e gauge espacialmente plano. A derivada analítica usa a equação linear dos modos e as restrições lineares. A consistência com diferença finita valida a implementação da derivada, não a ação cúbica nem a completude geométrica. A redução algébrica do resíduo ainda depende de verificar convenções, equações de fundo e possíveis termos de fronteira. Não é inferida nova física nem backreaction.
