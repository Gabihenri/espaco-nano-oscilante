# Ponte de normalização covariante–modal da fonte tensorial — Etapa 240

## 1. Motivação

As Etapas 200–201 usam duas apresentações da equação tensorial:
[
ddotgamma_{ij}+3Hdotgamma_{ij}-a^{-2}
abla^2gamma_{ij}
=rac{4kappa}{a^3}Lambda_{ij}{}^{lm}mathcal F_{lm},
]
com (mathcal F) como derivada funcional local, e
[
ddot h_s+3Hdot h_s+rac{k^2}{a^2}h_s
=rac{8kappa}{a^3}(A-dot B),
]
com (A,B) obtidos após projeção/integração espacial para uma polarização unitária e um perfil cossenoidal. Não são coeficientes intercambiáveis sem explicitar a projeção.

## 2. Ponte de projeção

Se a densidade projetada tem a forma (X(mathbf x)=X_kcos(mathbf kcdotmathbf x)), então
[
langlecos^2(mathbf kcdotmathbf x)angle=rac12,
qquad
X_k=2langlecos(mathbf kcdotmathbf x)X(mathbf x)angle.
]
Assim, o coeficiente local de Euler–Lagrange projetado, (mathcal F_k), e o coeficiente modal médio (A) obedecem, sob essa mesma convenção de polarização e perfil,
[
oxed{mathcal F_k=2A.}
]
Consequentemente,
[
rac{4kappa}{a^3}mathcal F_k
=rac{8kappa}{a^3}A.
]
O fator dois é a conversão entre amplitude cossenoidal extraída por projeção e média espacial do coeficiente da ação. Não é um fator de multiplicidade da soma dos modos conjugados.

## 3. Controle pelo vértice direto

Localmente,
[
mathcal F^{m dir}_{ij}
=rac a2,partial_iQ,partial_jQ.
]
Sua fonte covariante projetada é
[
S^{m dir}_{m cov}
=rac{4kappa}{a^3}rac a2
Lambda[partial Qpartial Q]
=rac{2kappa}{a^2}Lambda[partial Qpartial Q].
]
Na representação modal, (A_{m dir}=mathcal F^{m dir}_k/2), portanto
[
S^{m dir}_{m modal}
=rac{8kappa}{a^3}A_{m dir}
=rac{2kappa}{a^2}Lambda[partial Qpartial Q].
]
Os dois lados coincidem sem ajuste. Isso é consistente com os controles independentes das Etapas 199, 200, 201, 203 e 212.

## 4. O que a ponte não autoriza

1. Não se pode usar (4kappa a^{-3}mathcal F) e (8kappa a^{-3}A) com o mesmo símbolo de coeficiente sem a conversão (mathcal F_k=2A).
2. O fator dois da média/projeção não deve ser aplicado novamente como multiplicidade do par conjugado. Para campos reais escritos como cossenos, a realidade já está incorporada na amplitude real.
3. A ponte deve ser aplicada separadamente a cada bloco e à mesma convenção de polarização, volume e extração do modo. Não demonstra que os blocos geométricos e variacionais não diretos sejam iguais.
4. Para (Bdot h), a equação modal contém (-dot B). A derivada temporal não pode ser substituída por (B) nem omitida.
5. As fronteiras ([Bdelta h]) da variação da ação e ([fB]) da integração da fonte, (f=8kappa/a^3), continuam distintas.

## 5. Identidade residual na convenção modal

Após converter cada bloco local para amplitudes modais, a diferença deve ser escrita integralmente como
[
Delta_{m total}
=S_{m Lie}+S_{m ext}+S_{m mat}
-rac{8kappa}{a^3}
(A_{m dir}+A_{m shift}+A_{m grav}-dot B).
]
O controle direto cancela. O restante é
[
Delta_{m nd}
=S_{m Lie}+S_{m ext}
-rac{8kappa}{a^3}(A_{m shift}+A_{m grav}-dot B).
]
Esta expressão é a forma consistente para a próxima derivação funcional. Ela não afirma que o resíduo seja nulo, EOM-proporcional ou uma divergência total.

## 6. Verificação simbólica e classificação

O verificador SymPy testa:
- a extração cossenoidal (2langlecos^2angle=1);
- a ponte (mathcal F_k=2A) entre as duas normalizações;
- a igualdade do bloco direto nas duas convenções;
- a separação entre o fator de projeção e a soma de conjugados;
- a presença obrigatória de (-dot B);
- a distinção entre as duas fronteiras.

**Demonstrado:** conversão algébrica de normalização sob a convenção cossenoidal explicitada; igualdade direta em ambas as formas.

**Não demonstrado:** equivalência dos blocos não diretos, nem identidade funcional completa ADM–ação. A igualdade da fonte direta não permite extrapolação.

**Em aberto:** derivar a variação dos blocos não diretos diretamente na base modal já convertida, incluindo todos os canais e fronteiras, e comparar os operadores de Euler–Lagrange sem substituir as EOM dos modos prematuramente.

## 7. Reprodução

`python verificadores/ponte-normalizacao-covariante-modal-etapa240.py`
