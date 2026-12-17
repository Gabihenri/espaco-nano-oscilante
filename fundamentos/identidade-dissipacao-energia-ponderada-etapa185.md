# Identidade de dissipação da energia ponderada — Etapa 185

**Estado:** identidade algébrica exata para o operador discreto definido no código; verificação numérica automatizada em CI pendente.

## 1. Operador e produto interno

A discretização da Etapa 185 é
[
A_h=W^{-1}(-D_h^T K_hD_h),
qquad
W=operatorname{diag}(e^{3phi_j}),quad
K_h=operatorname{diag}(e^{phi_j}).
]
Como (phi_jinmathbb R), ambas as matrizes diagonais são definidas positivas. Defina
[
langle u,vangle_W=u^*Wv,qquad
|u|_W^2=u^*Wu.
]
Então, para todo vetor complexo (u),
[
langle u,A_huangle_W
=u^*WA_hu
=-u^*D_h^TK_hD_hu
=-(D_hu)^*K_h(D_hu)leq0.
]
Logo (A_h) é auto-adjunto no produto interno ponderado e semidefinido negativo.

## 2. Dissipação do semigrupo

Se (u'(s)=A_hu(s)), então
[
rac{d}{ds}|u(s)|_W^2
=u'(s)^*Wu(s)+u(s)^*Wu'(s)
=2operatorname{Re}langle u,A_huangle_W
=-2(D_hu)^*K_h(D_hu)leq0.
]
Portanto, (|e^{sA_h}u_0|_W) é não crescente para (sgeq0). A igualdade ocorre quando (D_hu=0), isto é, no núcleo do operador derivativo discreto (para a malha periódica usual, os modos constantes).

## 3. Conservação da massa ponderada

Se (D_hmathbf 1=0), então
[
mathbf 1^*WA_h
=-mathbf 1^*D_h^TK_hD_h
=-(D_hmathbf 1)^*K_hD_h=0.
]
Assim,
[
rac{d}{ds}(mathbf 1^*Wu(s))=0.
]
A massa ponderada é conservada, enquanto a norma ponderada é dissipada. São propriedades distintas e compatíveis.

## 4. O que foi acrescentado ao código

A função `run_energy_decay_case` calcula a norma L2 ponderada e a massa ponderada em vários valores de (s). Os testes automatizados verificam:
- monotonicidade da norma para uma sequência de tempos;
- conservação da massa dentro de tolerância numérica.

Arquivos:
- `simulacoes/etapa185_fluxo_calor_geometrico_modos_laterais.py`
- `simulacoes/test_etapa185_fluxo_calor_geometrico.py`

CI #10, run `50153663371`, commit `4083bba1156f2ff29929c9637b04eda25ef7f53b`: no momento do registro, ainda em execução. A identidade acima é uma prova algébrica para o operador implementado; a CI verifica a implementação numérica, não substitui a prova.

## 5. Limite físico

A dissipação demonstra estabilidade do semigrupo de calor discreto. Não demonstra estabilidade de perturbações cosmológicas, estabilidade da métrica dinâmica, nem backreaction semiclassica. Essas conclusões exigem equações físicas e variáveis dinâmicas próprias.

## 6. Histórico de validação e correções

- CI #10, run `50153663371`: falhou antes de carregar os testes, por uma sequência literal `\\n` introduzida no bloco de imports.
- CI #11, run `50153824902`: revelou uma segunda sequência literal `\\n` antes de um método de teste. Também falhou na análise sintática, antes da execução dos testes.
- Correções aplicadas no arquivo de testes; commit corretivo `b90e9f9da90ef490556fbf0e5878ebb33683bf6b`.
- CI #12, run `50153904215`: disparada para esse commit; estava na fila quando este registro foi atualizado.

Essas falhas são erros de sintaxe na camada de testes, não contraexemplos à identidade matemática da seção 1–3. Ainda assim, até a CI #12 terminar com sucesso, a implementação numérica adicional não deve ser marcada como homologada.
