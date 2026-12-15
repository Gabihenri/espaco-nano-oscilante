# Etapa 113 — resíduo de fatorização e vértices on-shell

## 1. Estado do repositório
HEAD verificado antes da etapa: ce01e0ba5d3776ac62cee4d7e31b58d564c9905b (branch main).

## 2. Pergunta
A divergência angular M_t ~ C[-1]/eps no ponto p=p* corresponde a um polo de fatorização com resíduo não nulo no denominador longitudinal D_L?

## 3. Separação do canal
No canal (0,2)|(1,3), a contribuição longitudinal é
M_L(eps) = - V_L(1,2,Q) V_L(3,4,-Q) / D_L(eps),
com polarização interna longitudinal e polarização externa transversal e_out=(-eps,sqrt(1-eps²),0).

O gerador de vértices da Etapa 54 foi usado para calcular separadamente os dois vértices cúbicos.

Na fatia b=4/5 e no segundo zero algébrico p* da Etapa 109, o cálculo simbólico dá:
V_left(eps=0,p*) = 0,
V_right(eps=0,p*) != 0.

Consequentemente, o numerador de fatorização no ponto on-shell é exatamente zero:
N_L(0,p*) = -V_left(0,p*) V_right(0,p*) = 0.

Logo, o resíduo no denominador do propagador é
R_L = lim(eps->0) D_L(eps) M_L(eps,p*) = 0.

**Resultado demonstrado para esta fatia e este canal:** o polo longitudinal tem resíduo de fatorização nulo no ponto p*. Não há polo simples com resíduo não nulo nesse ponto.

## 4. Por que a amplitude ainda diverge como 1/eps?
O denominador e o numerador têm ordens diferentes ao longo da curva angular escolhida:
D_L(eps) = d_2 eps² + O(eps⁴),
d_2 = -a²r = (50-40 sqrt(3))/69 != 0;
N_L(eps,p*) = n_1 eps + O(eps²),
n_1 != 0.

Portanto M_L(eps,p*) = (n_1/d_2) eps^(-1) + O(1).

O coeficiente calculado simbolicamente é exatamente o mesmo registrado na Etapa 111:
C[-1] =
11776*(-37047878896861965043920 + 21389602843851940611073 sqrt(3))*
(-13425425147482581 + 176018129668331200 sqrt(3))² /
(6830725665431642915784513682600404585751125*
(-1056580156954951537 + 610017262217764640 sqrt(3)))
≈ -0.00350607934895365000251225.

Assim, a divergência em eps é real para esta trajetória de aproximação, mas seu coeficiente não é o resíduo físico do polo em D_L. O resíduo em D_L é zero.

## 5. Auditoria da base de polarização
A base interna usada não é singular no limite:
e_L(eps) -> (-1,0,0),
e_T1(eps) -> (0,-1,0),
e_T2=(0,0,1).

Portanto, a divergência não pode ser atribuída a uma singularidade da normalização sqrt(Q²) ou a uma rotação singular dessa base específica.

A anulação do resíduo vem do vértice esquerdo on-shell, que zera exatamente em eps=0, e não de uma soma numérica aproximada entre estados internos.

## 6. O que foi e o que não foi estabelecido
**Demonstrado simbolicamente nesta fatia:** D_L tem zero quadrático; a base é regular; um dos vértices cúbicos on-shell zera; o numerador de fatorização zera; R_L=0; o quociente ainda tem termo 1/eps porque o numerador começa em ordem eps e o denominador em eps².

**Não demonstrado:** removibilidade em todo o espaço de cinemáticas; analiticidade/meromorfia em coordenada invariante independente; classificação física ou espúria da divergência angular; persistência do zero para b variável; supressão cúbica física.

O resultado de resíduo nulo não autoriza chamar a amplitude de regular: ao longo da curva usada ela continua divergindo como 1/eps.

## 7. Verificação computacional
Foi feita nesta sessão uma execução simbólica independente em SymPy, reconstruindo o gerador de vértices da Etapa 54 e separando o canal longitudinal. O verificador reprodutível publicado é verificadores/verificar_fatorizacao_polo_etapa113.py.

A execução do script no GitHub Actions/CI não foi verificada; não se afirma que o CI o executou.

## 8. Classificação epistemológica e decisão
**Demonstrado:** resíduo de fatorização longitudinal nulo no ponto p* para b=4/5, com vértice esquerdo nulo.

**Em aberto:** natureza geométrica da divergência 1/eps na vizinhança multidimensional da superfície on-shell.

O próximo passo é ampliar a cinemática com pelo menos uma segunda variável independente e estudar a vizinhança da superfície D_L=0. Isso permitirá distinguir um caminho tangente singular de uma singularidade genuína da amplitude. A continuação p*(b) continua suspensa.

## 9. Referências metodológicas
- S. Badger et al., “On-Shell Techniques for Tree-Level Amplitudes”, *Scattering Amplitudes in Quantum Field Theory*, Lecture Notes in Physics 1021 (2024), DOI https://doi.org/10.1007/978-3-031-46987-9_2.
- A. Brandhuber, J. Plefka e G. Travaglini, “The SAGEX review on scattering amplitudes Chapter 1: Modern fundamentals of amplitudes”, *J. Phys. A* 55 (2022) 443002, DOI https://doi.org/10.1088/1751-8121/ac8254.

Essas referências fornecem o critério geral de fatorização; o resultado específico foi calculado para o modelo e a fatia declarados. Não se reivindica originalidade.
