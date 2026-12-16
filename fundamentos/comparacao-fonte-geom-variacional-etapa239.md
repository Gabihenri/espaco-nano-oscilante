# Comparação da fonte tensorial geométrica e da variação da ação — Etapa 239

## 1. Pergunta e escopo

Confrontar, na convenção já fixada, a fonte tensorial obtida da equação espacial ADM com a fonte obtida pela variação da ação cúbica (hQQ). A comparação é feita por blocos, preservando normalizações, pares de Fourier, slots lapse–shift e termos de fronteira.

Não se presume que uma coincidência do vértice direto implique equivalência das fontes completas.

## 2. Duas equações e suas normalizações

Na definição covariante da fonte geométrica das Etapas 209–211:
[
ddotgamma_{ij}+3Hdotgamma_{ij}-a^{-2}
abla^2gamma_{ij}
=rac{2}{a^2}mathcal J^{(2)}_{ij,mathrm{TT}}.
]
A fonte inclui os blocos de Lie do shift, extrínseco e matéria:
[
mathcal J_{mathrm{TT}}^{(2)}
=Lambdaleft[mathcal L^{(2)}+mathcal B^{(2)}
+kappa,partial Q,partial Qight].
]

Na rota variacional, a ação reduzida é escrita
[
L_3=A(t)h+B(t)dot h,
qquad
S_{mathrm{var}}=rac{8kappa}{a^3}(A-dot B),
]
com a normalização modal e a média espacial especificadas na Etapa 201. A derivada temporal de (B) é obrigatória; a primeira variação também contém a fronteira ([B,delta h]_{t_i}^{t_f}).

A expressão (4kappa a^{-3}mathcal F) usada na forma covariante da Etapa 200 e a expressão (8kappa a^{-3}(A-dot B)) da amplitude reduzida da Etapa 201 pertencem a convenções de projeção/normalização distintas. Não se deve misturá-las sem reconstruir a correspondência entre (mathcal F), (A,B) e a amplitude modal.

## 3. Igualdade exata do bloco direto

Para o escalar canônico, a contribuição TT da tensão espacial é
[
mathcal J^{mathrm{direto}}_{ij,mathrm{TT}}
=kappaLambda_{ij}{}^{lm}[partial_lQ,partial_mQ].
]
A fonte geométrica correspondente é
[
S_{mathrm{geom,direto}}
=rac{2kappa}{a^2}Lambda[partial Q,partial Q].
]

Na ação cúbica, o vértice direto é
[
S_{mathrm{direto}}^{(3)}
=int dt,d^3x,rac a2gamma_{ij}partial_iQpartial_jQ.
]
Sua derivada funcional em relação ao tensor fornece
(mathcal F^{mathrm{direto}}_{ij}=(a/2)partial_iQpartial_jQ). Com a normalização da equação variacional covariante,
[
S_{mathrm{var,direto}}
=rac{4kappa}{a^3}rac a2
Lambda[partial Q,partial Q]
=rac{2kappa}{a^2}Lambda[partial Q,partial Q].
]
Portanto, **o bloco direto coincide exatamente**, inclusive no fator de escala e em (kappa), antes de usar as EOM dos modos escalares. Em Fourier, a soma ordenada pode ser simetrizada porque a polarização TT é simétrica; os fatores (i^2=-1) são comuns aos dois lados.

Esse resultado reproduz o controle independente já registrado nas Etapas 199, 200, 203 e 212. Não é um resultado novo sobre os demais blocos.

## 4. Resíduo que permanece após cancelar o bloco direto

Definindo (J_{mathrm{nd}}=J_{mathrm{Lie}}+J_{mathrm{extrínseco}}) e (A_{mathrm{nd}}=A_{mathrm{shift}}+A_{mathrm{grav}}), a comparação esquemática, após colocar ambos os lados na mesma normalização modal, reduz-se a
[
Delta_{mathrm{nd}}
=rac{2}{a^2}J_{mathrm{nd}}
-rac{8kappa}{a^3}(A_{mathrm{nd}}-dot B).
]
Esta é uma identidade de organização do resíduo, não uma afirmação de que os dois termos sejam iguais. A Etapa 214 já havia reportado discrepâncias numéricas herdadas de (0.9840739%) (90°) e (0.5870830%) (45°), após correção de erro no verificador extrínseco da Etapa 212. Esses valores são diagnósticos numéricos daquele protocolo e não provam nem refutam, isoladamente, uma identidade analítica.

## 5. Igualdade off-shell e on-shell

Da Etapa 229, a diferença entre as expressões off-shell e on-shell para a derivada do bloco temporal (B) é proporcional às EOM escalares:
[
Deltadot B_{90}
=-rac{a^3kappadot{arphi}^{,2}}{8H^2}
(mathcal E_pQ_q-mathcal E_qQ_p),
]
[
Deltadot B_{45}
=-rac{a^3kappadot{arphi}^{,2}}{8H^2}
mathcal E_pQ_q.
]
Logo essas diferenças se anulam quando as EOM pertinentes são impostas, mas não são identidades off-shell. A anulação de uma diferença na fonte sobre soluções não prova igualdade das ações nem igualdade de suas derivadas funcionais fora da superfície de soluções.

O bloco estático (A) também não pode ser descartado: a Etapa 226 encontrou coeficientes de controle não nulos
[
C_{11}^{90}=-rac{sqrt2kappa^2dot{arphi}^{,2}}{8H^2},
qquad
C_{11}^{45}=-rac{sqrt2kappa^2dot{arphi}^{,2}}{16H^2}.
]
Como registrado na Etapa 229, não se pode somar diretamente esses coeficientes estáticos à diferença de (dot B) como se fossem o mesmo objeto variacional. A combinação exige o funcional completo, todos os canais, a mesma normalização e as fronteiras.

## 6. Fronteiras e ordem das operações

Para (S_B=int Bdot h,dt):
[
delta S_B=[Bdelta h]_{t_i}^{t_f}-intdot B,delta h,dt.
]
Separadamente, ao integrar a fonte normalizada com (f=8kappa/a^3), (dot f=-3Hf):
[
int fdot B,dt=[fB]_{t_i}^{t_f}+3int HfB,dt.
]
As fronteiras ([Bdelta h]) e ([fB]) têm origens diferentes e não podem ser identificadas. A substituição das restrições antes da variação também não pode ser confundida com a variação independente de lapse e shift; a regra da cadeia funcional deve ser aplicada como nas Etapas 231–232.

## 7. Verificação simbólica desta etapa

O verificador SymPy confere:
1. igualdade exata das normalizações do bloco direto nas duas rotas;
2. equivalência do kernel Fourier ordenado e simetrizado após contração com polarização simétrica;
3. cancelamento algébrico do bloco direto na expressão do resíduo não direto;
4. caráter EOM-proporcional, mas não identicamente nulo, das diferenças off-shell/on-shell de (dot B);
5. não nulidade genérica dos coeficientes estáticos (C_{11}) e sua razão (1/2);
6. impossibilidade de inferir equivalência completa apenas da igualdade do bloco direto.

## 8. Conclusão e classificação

- **Demonstrado nesta etapa:** igualdade exata do bloco direto sob as normalizações covariante e modal explicitadas; organização do confronto após separar o bloco direto.
- **Herdado e rechecado simbolicamente:** diferenças EOM-proporcionais do canal (B), coeficientes estáticos (C_{11}) e distinção entre as fronteiras.
- **Ainda não demonstrado:** igualdade analítica do resíduo não direto; equivalência off-shell dos funcionais completos; equivalência por redefinição local de campos; igualdade global da soma sobre toda a rede de Fourier.
- **Em aberto:** derivar, numa única convenção modal, a identidade completa entre os kernels (J_{mathrm{Lie}}+J_{mathrm{extrínseco}}) e (A_{mathrm{shift}}+A_{mathrm{grav}}-dot B), incluindo todos os canais, restrições, fronteiras e eventuais termos proporcionais às EOM.

A compatibilidade FLRW global, a estabilidade não linear, backreaction e qualquer previsão observável permanecem fora do escopo.

## 9. Reprodução

`python verificadores/comparacao-fonte-geom-variacional-etapa239.py`
