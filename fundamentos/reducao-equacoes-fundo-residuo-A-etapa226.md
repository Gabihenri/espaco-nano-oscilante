# Redução do resíduo estático pelas equações de fundo — Etapa 226

## 1. Pergunta

A diferença estática \(\Delta_A\) identificada na Etapa 225 desaparece quando usamos as equações de fundo do modelo FLRW, mantendo os modos \(Q_p,Q_q\) e suas velocidades independentes?

A auditoria mantém fora do cálculo as equações de movimento dos modos perturbativos. Não há integração por partes, redefinição de campo nem ajuste de coeficientes.

## 2. Equações de fundo

Para GR plana com escalar canônico minimamente acoplado:
\[
3H^2=\kappa\left(\frac{\dot{\bar\phi}^2}{2}+V\right),
\qquad
\dot H=-\frac{\kappa}{2}\dot{\bar\phi}^{\,2},
\]
\[
\ddot{\bar\phi}+3H\dot{\bar\phi}+V_\phi=0.
\]
Logo:
\[
V=\frac{3H^2}{\kappa}-\frac{\dot{\bar\phi}^{\,2}}2,
\qquad
V_\phi=-\ddot{\bar\phi}-3H\dot{\bar\phi}.
\]

O perfil de fundo previamente definido é
\[
H=H_c-H_0\tanh(t/T),\quad
\dot H=-\frac{H_0}{T}\sech^2(t/T),
\]
\[
\dot{\bar\phi}=\frac{C}{T}\sech(t/T),\quad
\ddot{\bar\phi}=-\frac{\dot{\bar\phi}}T\tanh(t/T),
\quad C^2=\frac{2H_0T}{\kappa}.
\]
O verificador demonstra simbolicamente que esse perfil satisfaz Friedmann, Raychaudhuri e Klein–Gordon exatamente.

## 3. Redução algébrica

Partimos dos resíduos exatos da Etapa 225 e substituímos as restrições lineares:
\[
\alpha_k=\frac{\kappa\dot{\bar\phi}}{2H}Q_k,\qquad
\chi_k=\frac{\kappa a^2}{2Hk^2}
(\dot{\bar\phi}\dot Q_k+V_\phi Q_k+2V\alpha_k).
\]
Em seguida, eliminamos \(V\) e \(V_\phi\) pelas duas equações de fundo acima. A equação de Raychaudhuri é verificada no perfil, mas não acrescenta substituição ao resíduo nesta parametrização, que não contém \(\dot H\) explicitamente.

O resultado é bilinear nos dados independentes \(Q_p,\dot Q_p,Q_q,\dot Q_q\):
\[
\Delta_A=C_{00}Q_pQ_q+C_{01}Q_p\dot Q_q
+C_{10}\dot Q_pQ_q+C_{11}\dot Q_p\dot Q_q.
\]

Para 90°:
\[
C_{11}^{90}=-\frac{\sqrt2\kappa^2\dot{\bar\phi}^{\,2}}{8H^2},
\]
\[
C_{01}^{90}=\frac{2\sqrt2\kappa^2\dot{\bar\phi}^{\,2}}{5H}
+\frac{\sqrt2\kappa^2\ddot{\bar\phi}\dot{\bar\phi}}{8H^2}
+\frac{\sqrt2\kappa^3\dot{\bar\phi}^{\,4}}{16H^3},
\]
\[
C_{10}^{90}=\frac{\sqrt2\kappa^2\dot{\bar\phi}^{\,2}}{10H}
+\frac{\sqrt2\kappa^2\ddot{\bar\phi}\dot{\bar\phi}}{8H^2}
+\frac{\sqrt2\kappa^3\dot{\bar\phi}^{\,4}}{16H^3},
\]
\[
C_{00}^{90}=\frac{4\sqrt2\kappa}{5a^2}
-\frac{\sqrt2\kappa^2\ddot{\bar\phi}\dot{\bar\phi}}{2H}
-\frac{\sqrt2\kappa^3\dot{\bar\phi}^{\,4}}{4H^2}
-\frac{\sqrt2\kappa^2\ddot{\bar\phi}^{\,2}}{8H^2}
-\frac{\sqrt2\kappa^3\ddot{\bar\phi}\dot{\bar\phi}^{\,3}}{8H^3}
-\frac{\sqrt2\kappa^4\dot{\bar\phi}^{\,6}}{32H^4}.
\]

Para 45°:
\[
C_{11}^{45}=-\frac{\sqrt2\kappa^2\dot{\bar\phi}^{\,2}}{16H^2},
\]
\[
C_{01}^{45}=\frac{\sqrt2\kappa^2\dot{\bar\phi}^{\,2}}{10H}
+\frac{\sqrt2\kappa^2\ddot{\bar\phi}\dot{\bar\phi}}{16H^2}
+\frac{\sqrt2\kappa^3\dot{\bar\phi}^{\,4}}{32H^3},
\]
\[
C_{10}^{45}=\frac{\sqrt2\kappa^2\dot{\bar\phi}^{\,2}}{20H}
+\frac{\sqrt2\kappa^2\ddot{\bar\phi}\dot{\bar\phi}}{16H^2}
+\frac{\sqrt2\kappa^3\dot{\bar\phi}^{\,4}}{32H^3},
\]
\[
C_{00}^{45}=\frac{2\sqrt2\kappa}{5a^2}
-\frac{3\sqrt2\kappa^2\ddot{\bar\phi}\dot{\bar\phi}}{20H}
-\frac{3\sqrt2\kappa^3\dot{\bar\phi}^{\,4}}{40H^2}
-\frac{\sqrt2\kappa^2\ddot{\bar\phi}^{\,2}}{16H^2}
-\frac{\sqrt2\kappa^3\ddot{\bar\phi}\dot{\bar\phi}^{\,3}}{16H^3}
-\frac{\sqrt2\kappa^4\dot{\bar\phi}^{\,6}}{64H^4}.
\]

O coeficiente \(C_{11}\) é não nulo para \(\dot{\bar\phi}\ne0\) e \(H\ne0\), condições satisfeitas no fundo considerado em todo tempo finito. Portanto, a redução pelas equações de fundo não zera a diferença como identidade em dados de modo independentes.

## 4. O que foi e não foi concluído

**Demonstrado simbolicamente:**
- o perfil de fundo satisfaz as três equações de fundo;
- as restrições lineares e as equações de fundo levam aos coeficientes acima;
- o termo \(\dot Q_p\dot Q_q\) persiste com coeficiente não nulo nas duas geometrias.

**Não demonstrado:** que o resíduo seja irredutível sob EOM dos modos, uma redefinição de campo, identidades funcionais ou divergências totais. Como essas operações não foram incluídas, a persistência de \(C_{11}\) não prova inequivalência das ações.

**Em aberto:** comparação funcional completa das equações de Euler–Lagrange, incluindo as EOM dos modos e termos de fronteira espaciais e temporais. A identidade off-shell de \(\dot B\) da Etapa 224 continua sendo um bloco separado; não foi combinada aqui com \(\Delta_A\).

## 5. Reprodução

Execute:
python verificadores/reducao-equacoes-fundo-residuo-A-etapa226.py

O script SymPy verifica cinco propriedades: fechamento exato do fundo, eliminação de \(V,V_\phi\), persistência do resíduo, presença dos termos com velocidades independentes e exatidão das substituições. O workflow executa o mesmo verificador. Nenhum dado numérico ou coeficiente ajustado é usado.
