# Derivação variacional do coeficiente I da dobra C1 (γ = 0,03)

## Convenções e ordem correta

Com \(s=\sqrt{\delta}\), a expansão local é escrita

\[
x_\sigma=\Omega_\sigma-\Omega_c
=\sigma Cs+Ds^2+\sigma Es^3+Gs^4+\sigma Hs^5+Is^6+O(s^7).
\]

O coeficiente \(I\) é comum aos dois ramos. Ele aparece no termo de ordem \(s^7\) da equação implícita, porque sua contribuição cruza com o termo líder \(\sigma Cs\).

Seja \(F_{ij}=\partial_\varepsilon^i\partial_\Omega^jF\), avaliado no ponto crítico. Para o ramo positivo, defina

\[
X_0(s)=Cs+Ds^2+Es^3+Gs^4+Hs^5.
\]

A parte independente de \(I\) no coeficiente de \(s^7\) é

\[
N_I=[s^7]\sum_{i=0}^{3}\sum_{j=0}^{7}
\frac{F_{ij}}{i!j!}s^{2i}X_0(s)^j.
\]

A contribuição linear de \(I\) é \(C F_{02}I\). Portanto,

\[
\boxed{I=-\frac{N_I}{C F_{02}}.}
\]

A extração \([s^7]\) é finita e algébrica; o verificador implementa-a por convolução de polinômios truncados. A identidade do denominador é testada independentemente no código. O conjunto de sensibilidades necessário contém derivadas mistas até ordem total sete.

## Protocolo numérico

- Integrar as equações variacionais para \(F_{ij}\), com \(i+j\le7\), em três configurações DOP853.
- Recalcular \((\varepsilon_c,\Omega_c,C,D,E,G,H,I)\) em cada configuração.
- Localizar raízes diretas de \(F(\varepsilon_c+\delta,\Omega)=0\) nos dois ramos.
- Comparar erros absolutos e relativos das expansões truncadas em quatro, cinco e seis termos.
- Exigir estabilidade do ponto crítico, coeficientes, raízes e identidade de Liouville.
- Não aceitar o termo \(I\) apenas por ter sido calculado: a inclusão deve reduzir o erro máximo em relação à expansão de cinco termos.

## Validação numérica homologada

- CI `49879205583`, job `153709928766`: `success`.
- Commit testado: `be5897fc0259f4d25af48e8291ed5386a103ce6f`.
- Três configurações DOP853, seis valores de δ, dois ramos e 36 raízes diretas.
- I = 0,01911903351928; valores dos dois ramos coincidentes até as casas exibidas.
- Deriva relativa máxima dos coeficientes: 2,746692×10⁻¹³; deriva do ponto crítico: 8,215650×10⁻¹⁵.
- Deriva máxima das raízes: 4,796163×10⁻¹⁴; resíduo máximo de Liouville: 8,770762×10⁻¹⁵.
- Erro absoluto máximo: quatro termos 2,187974×10⁻⁹; cinco termos 2,185319×10⁻¹¹; seis termos 2,734146×10⁻¹².
- Ganho da expansão de seis sobre cinco termos: fator 7,992691.

A inclusão de Is⁶ melhora a aproximação na malha testada; não se presume melhora universal ao adicionar termos.

## Limitações

A extração formal do coeficiente não prova convergência da série. A comparação com raízes diretas é numérica e em malha finita; não fornece raio rigoroso de convergência, prova intervalar ou completude global das raízes.
