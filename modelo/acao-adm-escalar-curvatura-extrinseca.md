# Ação ADM escalar: expansão da curvatura extrínseca

**Etapa 32 — expansão de (K_{ij}K^{ij}-K^2) até segunda ordem.**

## 1. Convenções mantidas

Usamos assinatura ((-+++)), a ação de Einstein–Hilbert com constante cosmológica e
[
K_{ij}=rac{1}{2N}(dot h_{ij}-D_iN_j-D_jN_i),qquad
K=h^{ij}K_{ij}.
]
A parametrização escalar é
[
N=1+alpha,qquad N_i=partial_ieta,qquad
h_{ij}=a^2e^{2zeta}delta_{ij}.
]
Definimos (H=dot a/a), (E_{ij}=NK_{ij}) e
[
Lequiv a^{-2}partial^2eta.
]
O termo extrínseco da ação é
[
S_K=rac{M_{m Pl}^2}{2}int dt,d^3x,
rac{sqrt h}{N}(E_{ij}E^{ij}-E^2).
]

## 2. Conexão e tensor (E_{ij})

A conexão da métrica espacial conforme é
[
Gamma^k{}_{ij}=
delta^k_ipartial_jzeta+
delta^k_jpartial_izeta-
delta_{ij}partial^kzeta.
]
Como (N_i=partial_ieta),
[
D_iN_j+D_jN_i
=2partial_ipartial_jeta
-2Gamma^k{}_{ij}partial_keta.
]
Assim,
[
E_{ij}=a^2e^{2zeta}(H+dotzeta)delta_{ij}
-partial_ipartial_jeta
+Gamma^k{}_{ij}partial_keta.
]

É útil elevar um índice:
[
E^i{}_j=(H+dotzeta)delta^i_j
-a^{-2}e^{-2zeta}partial^ipartial_jeta
+a^{-2}e^{-2zeta}Gamma^k{}_{ij}partial_keta.
]
Até segunda ordem, a parte de shift de primeira ordem é
(-a^{-2}partial^ipartial_jeta). A parte de segunda ordem contém tanto
(2zeta a^{-2}partial^ipartial_jeta) quanto a conexão.

Em particular,
[
operatorname{Tr}E
=3(H+dotzeta)-L
+2zeta L+3a^{-2}partial_izetapartial_ieta
+O(3).
]
O termo proporcional a (partialzetapartialeta) vem da conexão; omiti-lo altera o resultado quadrático.

## 3. Contração extrínseca

Usamos a identidade matricial
[
E_{ij}E^{ij}-E^2
=operatorname{Tr}(E^2)-(operatorname{Tr}E)^2.
]
Escrevendo (E^i{}_j=(H+dotzeta)delta^i_j+B^i{}_j), resulta
[
operatorname{Tr}(E^2)-(operatorname{Tr}E)^2
=-6(H+dotzeta)^2
-4(H+dotzeta)operatorname{Tr}B
+operatorname{Tr}(B^2)-(operatorname{Tr}B)^2.
]
Na ordem quadrática, a última diferença contém
[
a^{-4}left[
(partial_ipartial_jeta)^2-(partial^2eta)^2
ight].
]
Sua integral espacial é nula sob condições periódicas ou condições de contorno que eliminem os termos de superfície:
[
int d^3x,(partial_ipartial_jeta)^2
=int d^3x,(partial^2eta)^2.
]

O termo de conexão na parte linear em (H) produz, antes da integração por partes,
[
-8Hzeta L-12Ha^{-2}partial_izetapartial_ieta.
]
Como
[
int d^3x,a^{-2}partial_izetapartial_ieta
=-int d^3x,zeta L,
]
a soma equivale a (+4Hzeta L) na densidade integrada espacial.

## 4. Multiplicação pelo volume ADM

O fator de medida é
[
rac{sqrt h}{N}
=a^3rac{e^{3zeta}}{1+alpha}
=a^3left[
1+3zeta+rac92zeta^2-alpha-3alphazeta+alpha^2
ight]+O(3).
]

Combinando-o com a contração extrínseca e descartando divergências espaciais, a parte quadrática fica
[
oxed{
egin{aligned}
S_K^{(2)}=rac{M_{m Pl}^2}{2}int dt,d^3x,a^3igg[
&-6dotzeta^2
+4dotzeta L
+16Hzeta L
-4alpha L
+12Halphadotzeta\
&-36Hzetadotzeta
-27H^2zeta^2
+18H^2alphazeta
-6H^2alpha^2
igg].
end{aligned}
}
]
Aqui (L=a^{-2}partial^2eta). A expressão foi mantida antes de usar equações de fundo; não se aplicaram as equações de Friedmann nem as equações variacionais de lapse e shift.

## 5. Controles e interpretação

- Para (alpha=eta=zeta=0), recupera-se a densidade de fundo (E_{ij}E^{ij}-E^2=-6H^2).
- O termo (-6dotzeta^2) tem o sinal esperado para a variável de curvatura antes de resolver as restrições; não é ainda o sinal cinético do modo físico reduzido.
- O shift aparece sem derivada temporal própria e continua sendo variável auxiliar.
- O termo (-6H^2alpha^2) pertence ao setor extrínseco; a combinação final do coeficiente de (alpha^2) depende da ação total e das relações de fundo.
- A expressão depende da convenção (N_i=+partial_ieta). Uma definição (N_i=-partial_ieta) troca os sinais dos termos lineares em (eta).

## 6. Limites desta etapa

Este arquivo fornece a expansão do setor extrínseco, com integração espacial explícita dos termos de Hessiana e da contribuição da conexão. Ainda não foram somados:
1. o termo de curvatura espacial da etapa 31;
2. o termo cosmológico;
3. o setor material EFT da etapa 30.

Portanto, não foram derivadas as restrições completas, a ação reduzida para (zeta), nem condições de estabilidade escalar gravitacional. A próxima etapa deve somar os três setores e verificar cuidadosamente os termos lineares usando as equações de fundo, antes de eliminar (alpha) e (eta).
