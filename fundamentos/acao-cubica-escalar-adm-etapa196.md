# Ação cúbica escalar em gauge espacialmente plana — Etapa 196

**Data:** 15/12/2026. Modelo: GR plana + escalar canônico minimamente acoplado. Convenções: assinatura (-,+,+,+), M_Pl²=1/κ, c=ℏ=1.

## 1. Escopo

Derivamos a ação de terceira ordem no setor escalar, mantendo a métrica espacial plana e omitindo perturbações tensoriais. A variável dinâmica é Q=δφ; lapse e shift são restrições. Para obter a ação até terceira ordem, basta substituir as soluções lineares dessas restrições. A contagem de ordens é padrão no formalismo ADM.

Não incluímos vértices QQh_ij, Qh_ijh_kl nem o setor tensorial puro. Também não calculamos função de três pontos ou bispectro.

## 2. Decomposição ADM e ação

ds²=−N²dt²+h_ij(dx^i+N^i dt)(dx^j+N^j dt),
h_ij=a²δ_ij, N=1+α, N_i=∂_iχ, φ=φ̄(t)+Q(t,x).

Assim N^i=a⁻²∂_iχ. Definimos E_ij=(1/2)(ḣ_ij−D_iN_j−D_jN_i)=a²Hδ_ij−∂_i∂_jχ.

Após descartar o termo de fronteira de Gibbons–Hawking–York:

S=∫dt d³x a³ { [E_ij E^ij−E²]/(2κN) + [φ̇−N^i∂_iφ]²/(2N) − N(∂Q)²/(2a²) − NV(φ) }.

Como h_ij é plano, a curvatura intrínseca tridimensional é zero.

## 3. Restrições lineares

A restrição de momento fornece

α₁ = κ φ̄dot Q/(2H).

A restrição Hamiltoniana fornece

∂²χ₁ = −κa²/(2H) [ φ̄dot Qdot + V_φ Q + 2Vα₁ ].

A inversão de Laplaciano para obter χ₁ requer condições de contorno/remoção do modo homogêneo; a expressão para ∂²χ₁ é local. As relações foram obtidas sem aproximação slow-roll e são aplicáveis onde H≠0. No fundo escolhido H_c>H_0>0, logo H(t)>0 para todo tempo finito. Diferentemente da gauge comóvel, não dividimos por φ̄dot para definir Q.

## 4. Ação escalar até terceira ordem

Defina Aχ=(∂_i∂_jχ₁)²−(∂²χ₁)². Após expandir a ação ADM até ordem cúbica, usar as equações de fundo e substituir as soluções lineares α₁,χ₁, a contribuição escalar é, antes de integrações por partes adicionais:

S_scalar^(3)=∫dt d³x a³ {

 [6H²α₁³ + (4H/a²)α₁²∂²χ₁ − (α₁/a⁴)Aχ]/(2κ)

 − (1/a²)Qdot ∂_iχ₁∂_iQ − (α₁/2)Qdot²

 + (α₁φ̄dot/a²)∂_iχ₁∂_iQ + α₁²φ̄dot Qdot − (1/2)α₁³φ̄dot²

 − α₁(∂_iQ)²/(2a²) − (1/2)α₁ V_φφ Q² − (1/6)V_φφφ Q³ }.

Todas as derivadas do potencial são avaliadas em φ̄(t). A expressão é a ação cúbica escalar no gauge especificado, módulo termos de fronteira e termos proporcionais às equações de fundo. O último termo é a interação potencial isolada na Etapa 195; os demais exibem acoplamentos induzidos pela gravidade e pelo shift.

**Contagem de ordens:** para a ação até ordem cúbica, basta inserir as soluções de primeira ordem das restrições. Correções de segunda ordem em α e N_i multiplicam as restrições de primeira ordem e não alteram a ação cúbica após impor as equações de restrição e descartar fronteiras. Isso não significa que as soluções de segunda ordem sejam nulas.

## 5. Fundo específico

H=H_c−H_0 tanh(t/T), a=a_0 exp(H_ct) cosh(t/T)^(−H_0T),
φ̄=C arcsin[tanh(t/T)], φ̄dot=(C/T)sech(t/T), C=sqrt(2H_0T/κ).

Com u=φ̄/C:
V=κ⁻¹[3(H_c−H_0 sin u)²−(H_0/T)cos²u],
V_φφ=[(3H_0T+1)(1−2tanh²(t/T))+3H_cT tanh(t/T)]/T²,
V_φφφ=sech(t/T)[3H_cT−(12H_0T+4)tanh(t/T)]/(CT²).

Para H_c=.3, H_0=.2, T=κ=a_0=1, o verificador avalia as restrições e a identidade da ação cúbica em amostras determinísticas.

## 6. Verificação independente

O verificador reconstrói a densidade ADM antes da expansão, trata N⁻¹ e os produtos como séries em um parâmetro formal λ, e compara o coeficiente de λ³ com a expressão fechada de S^(3). Também testa as restrições Hamiltoniana e de momento em primeira ordem, as equações de Friedmann e a derivada cúbica do potencial por diferenças finitas. É uma verificação algébrica/numerical do truncamento escolhido, não uma prova de estabilidade não linear.

## 7. Conclusões e limites

**Derivado:** ação cúbica do setor escalar em gauge espacialmente plana, incluindo termos de lapse e shift induzidos pela gravidade.

**Não calculado:** vértices com tensores, bispectro, evolução não linear de segunda ordem, correções de backreaction, renormalização ou estabilidade não linear global. Não identificamos escala física/nanométrica para o modelo.

A bibliografia consultada confirma o método ADM, o papel de lapse/shift como multiplicadores de Lagrange e a suficiência das soluções lineares das restrições para a ação cúbica. Resultados cosmológicos de slow-roll dos artigos citados não são transferidos automaticamente para este fundo, que não é um modelo slow-roll.

## 8. Reprodução

Executar: python verificadores/acao-cubica-escalar-adm-etapa196.py