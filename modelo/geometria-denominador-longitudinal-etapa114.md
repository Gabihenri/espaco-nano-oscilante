# Etapa 114 — degenerescência do denominador longitudinal na família cinemática

## 1. Estado do repositório
HEAD inicial verificado: `8e4e7f853471963720a3b6238dd6b029702b79a4`, branch `main`.

## 2. Pergunta e escopo
A curva angular da Etapa 113 pode ser ampliada, sem alterar a conservação de energia e momento já imposta, para uma vizinhança com uma segunda coordenada independente? E o denominador longitudinal define uma coordenada transversal regular nessa família?

Esta etapa faz uma auditoria algébrica da família existente. Ela **não** afirma ter parametrizado todo o espaço de fase físico de espalhamento (2\to2).

## 3. Identidade exata
Na família anterior:
[
a=c_L>0,\qquad b=c_T>0,\qquad
r=\frac{2a}{a+b},\qquad
n=(\cos\theta,\sin\theta,0),
]
[
Q^2=1+r^2-2r\cos\theta,\qquad
\Omega=br-a.
]
O denominador do modo longitudinal é (D_L=\Omega^2-a^2Q^2). Substituindo (r=2a/(a+b)), a simplificação simbólica exata dá
[
\boxed{D_L(\theta,b)=2a^2r(\cos\theta-1)
=\frac{4a^3}{a+b}(\cos\theta-1).}
]
Portanto, para (a,b>0), (D_L=0) precisamente em (\theta=0) (localmente, módulo a periodicidade angular). O parâmetro (b) altera o coeficiente, mas não desloca a superfície de zeros.

A expansão é
[
D_L=-\frac{2a^3}{a+b}\theta^2
+\frac{a^3}{6(a+b)}\theta^4+O(\theta^6).
]
Em particular,
[
\left.\partial_\theta D_L\right|_{\theta=0}=0,
\qquad
\left.\partial_b D_L\right|_{\theta=0}=0.
]
O Hessiano em ((\theta,b)) sobre (\theta=0) tem apenas a entrada angular não nula:
[
\left.\nabla^2D_L\right|_{\theta=0}
=\begin{pmatrix}
-4a^3/(a+b)&0\\
0&0
\end{pmatrix}.
]
Assim, (D_L) não é uma coordenada local regular nesse ponto da família ((\theta,b)): o gradiente se anula e o zero tem ordem dois na direção angular.

## 4. Interpretação correta
A família ((\theta,b)) tem duas variáveis, mas elas não são duas coordenadas cinemáticas independentes: (b) é um parâmetro do modelo (velocidade do modo transversal), enquanto (\theta) é a variável angular da configuração. Logo, esta ampliação **não satisfaz ainda** o objetivo de uma vizinhança on-shell com duas coordenadas cinemáticas independentes.

Ela fornece, contudo, um diagnóstico preciso: a aproximação anterior é quadraticamente tangente ao conjunto (D_L=0). Isso explica por que a simples regra de coordenada transversal (D_L\sim\theta) falha. A divergência (1/\theta) encontrada na Etapa 113 deve ser lida como comportamento ao longo dessa curva/família degenerada; a identidade, isoladamente, não determina se a amplitude completa possui ou não singularidade em outra direção do espaço de fase.

## 5. Numerador e fatorização
Não se declara nesta etapa que (N_L) seja divisível por (D_L) em um anel local de duas variáveis cinemáticas. O resultado (N_L(0,p_*)=0) da Etapa 113 é um valor em um ponto da fatia (b=4/5), e não prova anulação em uma vizinhança. Para testar divisibilidade é necessário construir coordenadas locais independentes que respeitem simultaneamente as condições on-shell externas, conservação de energia-momento e escolha de ramo das dispersões.

Também não se identifica (b) com a coordenada cinemática que falta, nem se confunde o parâmetro de acoplamento (p) com uma variável de momento.

## 6. Verificação computacional
O verificador `verificadores/verificar_geometria_denominador_etapa114.py` usa SymPy para:
- provar a identidade exata de (D_L);
- verificar que (D_L) e ambas as primeiras derivadas em ((\theta,b)) se anulam em (\theta=0);
- calcular a expansão angular e o Hessiano.

A álgebra foi executada independentemente nesta sessão. A publicação do script não equivale a execução no GitHub Actions; não se afirma que o CI o executou.

## 7. Literatura metodológica
A fatorização de amplitudes de árvore é formulada em termos de limites de invariantes de propagador on-shell e resíduos que se fatorizam em amplitudes menores; ver:
- S. Badger et al., “On-Shell Techniques for Tree-Level Amplitudes”, *Scattering Amplitudes in Quantum Field Theory*, LNP 1021 (2024), DOI: https://doi.org/10.1007/978-3-031-46987-9_2.
- A. Brandhuber, J. Plefka e G. Travaglini, “The SAGEX review on scattering amplitudes Chapter 1: Modern fundamentals of amplitudes”, *J. Phys. A* 55 (2022) 443002, DOI: https://doi.org/10.1088/1751-8121/ac8254.

Essas referências justificam distinguir o limite do invariante propagador de uma parametrização particular. Não estabelecem nada sobre a geometria específica desta EFT nem constituem reivindicação de originalidade.

## 8. Classificação epistemológica e próximo passo
**Demonstrado nesta família:** identidade fechada para (D_L); conjunto de zeros angular; anulação do gradiente e ordem quadrática do denominador na direção angular.

**Não demonstrado:** parametrização de duas coordenadas cinemáticas independentes; divisibilidade local de (N_L) por (D_L); regularidade ou singularidade da amplitude completa; classificação física/espúria da divergência.

**Próximo passo:** construir uma parametrização de espalhamento que varie independentemente pelo menos um invariante de transferência e uma variável tangencial, preservando as condições on-shell e conservação. Só então calcular o ideal local gerado por (D_L) e comparar com (N_L).
