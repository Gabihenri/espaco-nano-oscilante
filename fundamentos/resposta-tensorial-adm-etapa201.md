# Resposta tensorial da ação ADM completa hQQ — Etapa 201

**Data:** 15/12/2026  
**Fundo:** \(H=H_c-H_0\tanh(t/T)\), com \(H_c=0.3\), \(H_0=0.2\), \(T=\kappa=a_0=1\).  
**Truncamento:** setor escalar linear como fonte; tensor TT de segunda ordem; campos planares independentes de \(z\).  
**Objetivo:** variar a ação cúbica \(hQQ\) da Etapa 200 e comparar a resposta tensorial completa com a resposta do vértice direto.

## 1. Auditoria bibliográfica

A variação da ação cúbica com um tensor e dois escalares é um procedimento estabelecido para obter a equação de ondas gravitacionais induzidas. A revisão de Domènech discute a distinção entre modos tensoriais e observáveis e a dependência de gauge em segunda ordem. Ota, Macpherson e Coulton propõem uma projeção TT covariante da curvatura extrínseca para construir uma quantidade geométrica. Esses trabalhos fundamentam o método e a cautela interpretativa, não validam automaticamente o modelo ou a ação específica deste projeto.

Referências:
- Domènech, G. (2021), *Scalar Induced Gravitational Waves Review*, Universe 7, 398.
- Ota, A., Macpherson, H. J. & Coulton, W. R. (2022), *Covariant transverse-traceless projection for secondary gravitational waves*, Phys. Rev. D 106, 063521, DOI: 10.1103/PhysRevD.106.063521.
- Domènech, G. & Sasaki, M. (2021), *Approximate gauge independence of the induced gravitational wave spectrum*, Phys. Rev. D 103, 063531, DOI: 10.1103/PhysRevD.103.063531.
- Tomikawa, K. & Kobayashi, T. (2020), *Gauge dependence of gravitational waves generated at second order from scalar perturbations*, Phys. Rev. D 101, 083529, DOI: 10.1103/PhysRevD.101.083529.

A literatura destaca que o tensor métrico de segunda ordem não é, por si só, um observável independente de gauge. Portanto, \(h_s(t)\) nesta etapa é uma resposta perturbativa na gauge escolhida, não uma previsão observacional de ondas gravitacionais.

## 2. Variação da ação

Escrevemos a ação cúbica da Etapa 200, para uma polarização unitária \(e^s_{ij}\) e modo espacial \(\cos(\mathbf k\cdot\mathbf x)\), na forma reduzida
\[
L_3(t)=A(t)h_s(t)+B(t)\dot h_s(t).
\]
Os coeficientes \(A\) e \(B\) são obtidos por integração espacial da densidade cúbica sobre a caixa periódica. A equação de Euler–Lagrange, combinada com a ação tensorial quadrática da Etapa 199, resulta em
\[
\boxed{
\ddot h_s+3H\dot h_s+\frac{k^2}{a^2}h_s
=\frac{8\kappa}{a^3}\left[A(t)-\frac{dB}{dt}\right].
}
\]
A normalização usa \(e^s_{ij}e^s_{ij}=1\) e a média espacial de \(\cos^2(\mathbf k\cdot\mathbf x)=1/2\). Assim, o termo com \(\dot h_s\) não pode ser tratado como uma contribuição algébrica comum: sua derivada temporal entra na fonte.

Decompomos
\[
A=A_{\rm direto}+A_{\rm shift}+A_{\rm grav},
\qquad B=B_{\rm grav}.
\]
Logo,
\[
S_s^{\rm ADM}=\frac{8\kappa}{a^3}
\left[
A_{\rm direto}+A_{\rm shift}+A_{\rm grav}
-\dot B_{\rm grav}
\right].
\]
O controle direto recupera
\[
S_s^{\rm direto}
=-\frac{2\kappa}{a^2}A_p(t)A_q(t)
e^s_{ij}p_iq_j,
\]
a expressão independente já usada na Etapa 199.

## 3. Evolução dos modos escalares

Os modos pais obedecem
\[
\ddot Q_k+3H\dot Q_k+
\left(\frac{k^2}{a^2}+M_Q^2\right)Q_k=0,
\]
com \(M_Q^2\) da Etapa 191:
\[
M_Q^2=V_{\phi\phi}
-\kappa\left[
3\dot{\bar\phi}^{\,2}
+\frac{d}{dt}\left(\frac{\dot{\bar\phi}^{\,2}}{H}\right)
\right].
\]
Condições iniciais: \(Q_p(-3)=Q_q(-3)=10^{-3}\), velocidades iniciais nulas. A resposta tensorial inicia com \(h_s(-3)=\dot h_s(-3)=0\). Integramos até \(t=3\).

As restrições lineares são resolvidas modo a modo:
\[
\alpha_1=\frac{\kappa\dot{\bar\phi}}{2H}Q,
\quad
\partial^2\chi_1=-\frac{\kappa a^2}{2H}
(\dot{\bar\phi}\dot Q+V_\phi Q+2V\alpha_1).
\]
A inversão espectral de Laplaciano elimina o modo homogêneo.

## 4. Resultados numéricos

Malha espacial periódica \(16\times16\), passo temporal de referência \(0.04\), verificação de convergência com passo \(0.02\). Polarização \(+\) e geometrias:
- \(90^\circ\): \(\mathbf p=(2,0,0)\), \(\mathbf q=(0,1,0)\);
- \(45^\circ\): \(\mathbf p=(2,0,0)\), \(\mathbf q=(1,1,0)\).

| Grandeza | \(90^\circ\) | \(45^\circ\) |
|---|---:|---:|
| Pico da fonte direta | \(1.72388\times10^{-5}\) | \(8.61939\times10^{-6}\) |
| Pico da fonte ADM completa | \(1.71647\times10^{-5}\) | \(8.58284\times10^{-6}\) |
| Pico de \(|h_+|\), direto | \(2.28325\times10^{-7}\) | \(7.93404\times10^{-8}\) |
| Pico de \(|h_+|\), completo | \(2.26213\times10^{-7}\) | \(7.81747\times10^{-8}\) |
| Mudança relativa no pico da resposta | \(-0.925\%\) | \(-1.469\%\) |
| \(h_+(t=3)\), completo | \(3.49175\times10^{-8}\) | \(3.43570\times10^{-8}\) |

As contribuições máximas em módulo das parcelas shift e gravitacional são, respectivamente:
- \(90^\circ\): \(8.91032\times10^{-8}\) e \(1.13279\times10^{-7}\);
- \(45^\circ\): \(2.94008\times10^{-8}\) e \(6.71564\times10^{-8}\).

Esses picos ocorrem em geral em instantes diferentes; não devem ser somados nem interpretados como frações positivas. A fonte completa é construída ponto a ponto no tempo, incluindo \(-\dot B\).

## 5. Verificações

O verificador automatizado aprovou cinco testes:
1. recuperação do kernel direto da Etapa 199, com erro relativo inferior a \(10^{-10}\);
2. diferença entre a fonte completa e a fonte direta isolada;
3. dependência angular da resposta;
4. convergência temporal ao reduzir \(\Delta t\) de \(0.04\) para \(0.02\);
5. finitude da resposta nas duas geometrias.

Na configuração de \(90^\circ\), a variação relativa entre passos \(0.04\) e \(0.02\) foi inferior a \(5\times10^{-5}\) para os picos da fonte e da resposta tensorial.

## 6. Conclusão e limites

**Derivado:** a equação de Euler–Lagrange contém \(A-\dot B\), e não apenas os coeficientes algébricos da ação. O controle direto reproduz o kernel da Etapa 199.

**Verificado numericamente:** dentro da ação cúbica publicada na Etapa 200, os termos de shift e gravitacionais modificam a fonte e reduzem o pico de \(|h_+|\) em aproximadamente \(0.9\%\) e \(1.5\%\) nos dois exemplos.

**Não demonstrado:** que o tensor de segunda ordem calculado seja um observável independente de gauge; que o setor \(hQQ\) isolado seja a descrição completa de todas as perturbações; ou que haja produção física mensurável de ondas gravitacionais.

**Em aberto:** auditoria algébrica independente de todos os termos da ação hQQ, comparação com equações de Einstein de segunda ordem em gauge alternativo, projeção TT covariante, setor vetorial, espectro estocástico e backreaction. Não há conversão para escala nanométrica.

## 7. Reprodução

Executar: python verificadores/resposta-tensorial-adm-etapa201.py
