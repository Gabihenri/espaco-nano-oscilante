# Hiato espectral e desigualdade de Poincaré ponderada — Etapa 185

**Estado:** demonstração finito-dimensional exata para o operador discreto; cálculo numérico do hiato e regressão automatizada adicionados, CI #16 pendente.

## 1. Forma simétrica

O operador é
[
A_h=W^{-1}(-D^TKD),qquad W=operatorname{diag}(e^{3phi_j}),quad K=operatorname{diag}(e^{phi_j}).
]
Defina
[
H=W^{-1/2}D^TKDW^{-1/2}.
]
Como (K) é definida positiva,
[
v^THv=(DW^{-1/2}v)^TK(DW^{-1/2}v)geq0.
]
Logo (H) é simétrica e semidefinida positiva. Ela é similar a (-A_h), portanto possui o mesmo espectro de (-A_h).

Como a derivada espectral periódica anula constantes e seu núcleo é exatamente o espaço das constantes, o núcleo de (H) é gerado por (W^{1/2}mathbf 1). Denote por (lambda_1>0) o menor autovalor positivo de (H), o hiato espectral discreto.

## 2. Poincaré ponderada

Se (u) tem média ponderada nula, (mathbf 1^TWu=0), então (v=W^{1/2}u) é ortogonal a (W^{1/2}mathbf 1). Pelo princípio min-max,
[
rac{u^*D^TKDu}{u^*Wu}
=rac{v^*Hv}{v^*v}geqlambda_1.
]
Assim,
[
oxed{|Du|_K^2geqlambda_1|u|_W^2,quad mathbf1^TWu=0.}
]

## 3. Decaimento exponencial

A média ponderada é conservada pelo semigrupo. Para dado inicial de média ponderada nula, a solução permanece nesse subespaço. Usando a identidade de energia,
[
rac{d}{ds}|u(s)|_W^2=-2|Du(s)|_K^2
leq-2lambda_1|u(s)|_W^2.
]
Portanto,
[
oxed{|u(s)|_Wleq e^{-lambda_1s}|u(0)|_W.}
]
Este é um limite de estabilidade quantitativo para o semigrupo discreto, não apenas monotonicidade.

## 4. Verificação computacional

O código calcula (lambda_1) por diagonalização simétrica de (H), e avalia quocientes de Rayleigh de vetores projetados no subespaço de média ponderada zero. O teste verifica:
- autovalor nulo numérico próximo de zero;
- hiato estritamente positivo;
- quocientes de Rayleigh não inferiores ao hiato calculado.

Arquivos:
- `simulacoes/etapa185_fluxo_calor_geometrico_modos_laterais.py`
- `simulacoes/test_etapa185_fluxo_calor_geometrico.py`

CI #16, run `50154543406`, commit `2843ed2d3bc35e867ad1fa6078122c0255680355`: pendente no momento deste registro.

## 5. Limite de interpretação

A estimativa é válida para o operador discreto e para o subespaço de média ponderada nula. O valor de (lambda_1) depende de (N,arepsilon,k). Não é uma taxa física em segundos, nem prova estabilidade de perturbações cosmológicas ou da métrica dinâmica. A auditoria dimensional de (s) continua válida.


## 6. Correção da hipótese discreta: malha de Fourier ímpar

A formulação anterior omitia uma condição essencial. Na matriz de derivação de Fourier real em número **par** de pontos, o modo de Nyquist tem derivada discreta nula. Assim, além das constantes, aparece um segundo vetor no núcleo de (D). Nesse caso, a desigualdade de Poincaré no espaço definido apenas por média ponderada nula não é válida em geral.

A hipótese correta para a implementação atual é usar (N) ímpar. Para (N) ímpar, a derivada espectral periódica tem núcleo exatamente igual às constantes; portanto, o argumento do núcleo unidimensional, o princípio min-max e o limite exponencial ficam válidos.

A rotina agora:
- rejeita (N) par;
- conta numericamente os modos nulos e exige exatamente um;
- exige vetor de dimensão (N) no quociente de Rayleigh.

Os testes usam (N=33), rejeitam explicitamente (N=32) e comparam o hiato em (N=25,33,41). Esta correção restringe a afirmação anterior: **a prova do hiato e Poincaré é válida na discretização ímpar atualmente implementada; os resultados de dissipação para grades pares continuam válidos, mas não implicam a desigualdade de Poincaré apenas com a condição de média nula.**


## 7. Varredura paramétrica exploratória do hiato

Foi calculado o hiato para (N=41), (k=1,2,3,4) e amplitudes (arepsilon=0,0.01,0.03,0.05,0.10). Para os dois modos comparados no teste de regressão:

| (arepsilon) | (lambda_1), (k=1) | (lambda_1), (k=2) |
|---:|---:|---:|
| 0.00 | 1.000000 | 1.000000 |
| 0.01 | 0.999917 | 0.980101 |
| 0.03 | 0.999250 | 0.940932 |
| 0.05 | 0.997920 | 0.902642 |
| 0.10 | 0.991726 | 0.811034 |

Para (k=3), os valores são (0.999590, 0.996324, 0.989854, 0.960612) nas quatro amplitudes positivas; para (k=4), (0.999683, 0.997157, 0.992134, 0.969137).

**Padrão numérico observado:** nesta faixa e nesta discretização, o hiato diminui com a amplitude para cada (k) avaliado. A redução é muito mais intensa para (k=2) do que para (k=1). Isso é um resultado numérico do operador adotado, não uma lei universal para todos os perfis (phi), nem uma instabilidade física demonstrada.

Foi acrescentado o teste `test_weighted_spectral_gap_decreases_with_amplitude`, que verifica monotonicidade nas cinco amplitudes para (k=1,2) e exige maior variação total em (k=2). A CI correspondente ainda precisa ser confirmada.


### Ampliação da regressão por modos

Após a aprovação da CI #19, o teste foi ampliado para (k=1,2,3,4), mantendo (N=41) e as cinco amplitudes. Agora ele exige monotonicidade amostral em cada um dos quatro modos e verifica que a queda total em (k=2) supera as quedas em (k=1,3,4). O commit desta ampliação é `8a28726b62a5652f8e89861dec2b15f524702e05); **esta versão ampliada ainda não tem execução de CI confirmada**. A aprovação 14/14 anterior cobre a versão precedente do teste, que comparava (k=1,2).
