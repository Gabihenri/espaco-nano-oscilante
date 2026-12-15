# Hierarquia de escalas e janela de validade do gradiente escalar

**Etapa 43 — teste condicional de uma janela sub-horizonte e abaixo da escala de interação.**

## 1. Resultado do segundo ponto

Mantemos
\[
x=\frac1{200},\quad y=\frac1{100},\quad
\Lambda=0,\quad c_1=c_2=1.
\]
O ponto tem
\[
f=-\frac9{20},\quad
H^2=\frac{19}{40}\frac{b}{M_{\rm Pl}^2},\quad
C_E=\frac{129}{400}b.
\]
A redução escalar auditada fornece
\[
K(r)=\frac9{20r+27}>0,
\]
\[
\mathcal G(r)=
\frac{3(17200r^2+63240r+57267)}
{400(20r+27)^2}>0,
\]
e
\[
c_{\rm eff}^2=-\lim_{r\to\infty}\frac{M_{\rm Pl}^2\mathcal G}{Kp_{\rm phys}^2}
=-\frac{43}{60}.
\]
Aqui \(r=M_{\rm Pl}^2p_{\rm phys}^2/b\). O sinal é adverso; resta verificar se a região de momento pode ser controlada.

## 2. Escala de interação estimada

Como \(x=c_1b/\Lambda_{\rm EFT}^4=1/200\) e \(y=c_2b/\Lambda_{\rm EFT}^4=1/100\), com \(c_1=c_2=1\), o coeficiente maior sugere a escala
\[
\Lambda_{\rm coeff}=\left(\frac{b}{0.01}\right)^{1/4}
=\sqrt{10}\,b^{1/4}.
\]
**Cuidado:** esta é a escala inferida dos coeficientes escritos na função \(F\), não uma determinação rigorosa do cutoff físico ou da escala de unitariedade. Operadores com derivadas adicionais e a normalização canônica dos fonons podem baixar a escala efetiva de validade.

A escala de Hubble do fundo é
\[
H=\sqrt{\frac{19}{40}}\frac{b^{1/2}}{M_{\rm Pl}}.
\]
Logo
\[
\boxed{
\frac{H}{\Lambda_{\rm coeff}}
=\sqrt{\frac{19}{400}}\frac{b^{1/4}}{M_{\rm Pl}}
\simeq0.217945\frac{b^{1/4}}{M_{\rm Pl}}.
}
\]
Ao contrário do exemplo adimensional anterior com \(b^{1/4}=M_{\rm Pl}\), a hierarquia depende da escala absoluta \(b^{1/4}/M_{\rm Pl}\).

## 3. Exemplo sub-Planckiano ilustrativo

Escolha-se, apenas para testar a possibilidade de hierarquia,
\[
\frac{b^{1/4}}{M_{\rm Pl}}=10^{-6}.
\]
Então
\[
\frac{H}{\Lambda_{\rm coeff}}
\simeq2.17945\times10^{-7}.
\]
Escolhendo o momento geométrico médio
\[
p_{\rm phys}=\sqrt{H\Lambda_{\rm coeff}},
\]
obtemos
\[
\boxed{\frac{p_{\rm phys}}H\simeq2142,}
\qquad
\boxed{\frac{p_{\rm phys}}{\Lambda_{\rm coeff}}
\simeq4.668\times10^{-4}.}
\]
A taxa de crescimento assintótica estimada é
\[
\Gamma\simeq\sqrt{\frac{43}{60}}\,p_{\rm phys},
\qquad
\frac{\Gamma}{H}\simeq1813.
\]
Assim, **se** \(\Lambda_{\rm coeff}\) for representativa do cutoff real e se os operadores omitidos forem suprimidos por essa escala, há uma faixa de momentos que é profundamente sub-horizonte e muito abaixo da escala estimada, na qual o gradiente negativo não é apenas um limite formal.

## 4. O que foi e não foi estabelecido

**Estabelecido dentro do benchmark truncado:**
- o segundo ponto tem coeficiente cinético positivo;
- a assíntota escalar tem \(c_{\rm eff}^2=-43/60\);
- a razão \(H/\Lambda_{\rm coeff}\) pode ser parametricamente pequena quando \(b^{1/4}\ll M_{\rm Pl}\);
- existe então uma escolha intermediária \(p=\sqrt{H\Lambda_{\rm coeff}}\) com \(H\ll p\ll\Lambda_{\rm coeff}\).

**Ainda não estabelecido:**
- que \(\Lambda_{\rm coeff}\) coincide com o cutoff físico ou com a escala de unitariedade;
- que todos os operadores de derivadas superiores são pequenos nessa janela;
- que a configuração de fundo permanece válida por tempo suficiente;
- que a escala \(b^{1/4}\) se relaciona à escala nanométrica da hipótese inicial;
- que o resultado da EFT mínima se transfere para outro mecanismo microfísico.

O exemplo \(b^{1/4}/M_{\rm Pl}=10^{-6}\) é uma demonstração de possibilidade de hierarquia, não uma calibração observacional ou uma identificação com \(1\,\mathrm{nm}\).

## 5. Conclusão

A objeção de que a instabilidade só aparece acima do cutoff não pode ser sustentada apenas pelo exemplo \(b^{1/4}=M_{\rm Pl}\). Em escalas sub-Planckianas, a hierarquia \(H\ll\Lambda_{\rm coeff}\) pode ser grande e o gradiente negativo pode aparecer numa faixa intermediária. A conclusão permanece condicional à identificação do cutoff e à ausência de operadores superiores relevantes.

## 6. Próxima etapa

A próxima tarefa é auditar a normalização canônica dos fonons e estimar a escala de unitariedade a partir das interações cúbicas e quárticas da mesma EFT. Só depois poderemos substituir \(\Lambda_{\rm coeff}\) pelo cutoff efetivo e afirmar que a janela calculada é controlada. Também é necessário começar a ligar \(b\), \(q\) e os parâmetros da EFT à escala física pretendida, sem identificar arbitrariamente \(b^{1/4}\) com \(1\,\mathrm{nm}^{-1}\).
