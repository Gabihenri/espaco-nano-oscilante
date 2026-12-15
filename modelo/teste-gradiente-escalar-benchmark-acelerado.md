# Teste de gradiente escalar no benchmark acelerado da EFT mínima

**Etapa 41 — avaliação de um ponto explícito da janela local.**

## 1. Ponto de teste e hipóteses

Escolhemos o ponto já usado na análise local:
\[
x=\frac{c_1b}{\Lambda_{\rm EFT}^4}=\frac1{100},
\qquad
y=\frac{c_2b}{\Lambda_{\rm EFT}^4}=0.
\]
Tomamos \(\Lambda=0\), \(M_{\rm Pl}=1\), \(b=1\) como unidades de referência. Então
\[
f=-\frac{11}{25},\quad
F_0=-\frac{141}{100},\quad
H^2=\frac{47}{100},\quad
C_E=\frac{61}{200}.
\]
O fundo satisfaz \(\dot H=bf=-0.44\), e a aceleração é positiva pois \(3x+y=0.03>0\). As velocidades locais desacopladas das etapas 27–29 são
\[
c_T^2=1,\qquad c_L^2=\frac{10}{11}<1.
\]
Este ponto é, portanto, um teste particularmente útil: aceleração e subluminalidade local coexistem, mas ainda falta o teste escalar gravitacional acoplado.

Introduzimos
\[
r=\frac{p_{\rm phys}^2}{b}=\frac{k^2}{a^2b}\ge0.
\]
As expressões seguintes pertencem ao truncamento EFT quadrático e à ação reduzida das etapas 39–40. Não se supõe que o limite formal \(r\to\infty\) esteja automaticamente dentro do cutoff.

## 2. Coeficientes reduzidos

A ação corrigida, após eliminar lapse e shift e integrar \(B_k u\dot u\) por partes, é
\[
\mathcal L_{k,\rm red}^{(2)}=K(r)\dot u^2+\mathcal G(r)u^2.
\]
Para este ponto,
\[
\boxed{K(r)=\frac{11}{25r+33}>0,}
\]
e
\[
\boxed{
\mathcal G(r)=
\frac{7625r^2+27170r+24321}
{40(25r+33)^2}.
}
\]
O numerador e o denominador têm coeficientes estritamente positivos. Logo
\[
\mathcal G(r)>0\qquad (r\ge0).
\]
A equação variacional é
\[
\ddot u+\frac{\dot K}{K}\dot u-\frac{\mathcal G}{K}u=0.
\]
O sinal de \(\mathcal G\) corresponde a um termo de massa/frequência ao quadrado negativo na convenção usual de oscilador. O modo não é oscilatório no fundo congelado.

## 3. Limite de grande momento físico

Formalmente,
\[
K(r)\sim\frac{11}{25r},\qquad
\mathcal G(r)\longrightarrow\frac{61}{200}.
\]
Assim,
\[
\frac{\mathcal G}{K}
\sim\frac{61}{88}r
=\frac{61}{88}\frac{p_{\rm phys}^2}{b}.
\]
No regime em que esse limite é simultaneamente sub-horizonte e ainda abaixo do cutoff da EFT, a parte principal da equação tem
\[
\omega^2\simeq-\frac{61}{88}\,p_{\rm phys}^2.
\]
Portanto o benchmark apresenta **instabilidade de gradiente no setor escalar acoplado** nesse regime, apesar de \(K>0\) e apesar das velocidades locais desacopladas \(c_L^2=10/11\), \(c_T^2=1\).

A distinção é importante: as velocidades das etapas 27–29 foram obtidas no limite local desacoplado do sólido. A redução ADM inclui o acoplamento com as restrições gravitacionais e é o teste pertinente para o modo cosmológico escalar completo.

## 4. Limite de pequeno \(r\)

Formalmente,
\[
K(0)=\frac13,\qquad \mathcal G(0)=\frac{67}{120},
\qquad \frac{\mathcal G(0)}{K(0)}=\frac{67}{40}.
\]
Esse limite não deve ser interpretado como o modo homogêneo \(k=0\): a variável \(u=-k^2E_k\) e a redução longitudinal foram definidas para \(k\ne0\). O resultado apenas descreve a aproximação \(k/a\to0\) dentro da família de modos não nulos, antes de resolver separadamente o setor homogêneo.

## 5. Conclusão conservadora

- **Ghost cinético:** ausente neste benchmark, pois \(K(r)>0\).
- **Gradiente:** sinal desfavorável no limite formal de grande \(r\), com \(c_{\rm eff}^2=-61/88\).
- **Aceleração:** presente no ponto escolhido.
- **Subluminalidade local desacoplada:** presente, mas não suficiente para assegurar estabilidade cosmológica acoplada.
- **Validade EFT:** não demonstrada para o limite \(r\to\infty\). É necessário especificar \(\Lambda_{\rm EFT}\), a amplitude e a escala física do fundo, e mostrar que existe uma janela \(H\ll p_{\rm phys}\ll\Lambda_{\rm EFT}\) onde o sinal adverso já domina.

Assim, o ponto não é um exemplo de solução estável. O resultado é um contraexemplo à inferência de que aceleração + ausência de ghost + velocidades locais subluminais bastariam para garantir estabilidade escalar gravitacional.

## 6. Reprodutibilidade

O cálculo exato com racionais está no script verificadores/verificar_gradiente_escalar_pullback_etapa41.py.
Ele reproduz \(K(r)\), \(\mathcal G(r)\), os limites assintóticos e a positividade do numerador para \(r\ge0\).

## 7. Próxima etapa

Auditar a derivação do coeficiente espacial em um segundo ponto da região permitida e verificar a janela hierárquica \(H\ll p_{\rm phys}\ll\Lambda_{\rm EFT}\). Em paralelo, examinar se operadores superiores da EFT podem alterar o sinal antes de alcançar o regime em que o termo adverso domina. Não se deve classificar o modelo inteiro como inviável a partir de um único ponto e de um truncamento finito.
