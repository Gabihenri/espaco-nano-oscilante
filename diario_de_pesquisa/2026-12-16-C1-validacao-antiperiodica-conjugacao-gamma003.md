# Validação cruzada da neutralidade antiperiódica C1 (γ = 0,03)

**Data:** 16/12/2026  
**Repositório:** `Gabihenri/espaco-nano-oscilante`  
**Branch:** `main`  
**CI:** [49820348468](https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49820348468) — aprovada  
**Job:** `153500724722` (`antiperiodic-cross-check`)  
**Commit testado:** `746efc61da03a1b09d2aad32ec61dfd5531436e3`

## Pergunta

As dez raízes neutras antiperiódicas refinadas anteriormente satisfazem, independentemente, a conjugação entre a monodromia amortecida e a equação transformada sem amortecimento?

## Relações analíticas

Para
[
q''+2\gamma q'+[1+\varepsilon\cos(\Omega t)]q=0,
\qquad q=e^{-\gamma t}y,
]
temos
[
y''+[1-\gamma^2+\varepsilon\cos(\Omega t)]y=0.
]
Com
[
S=\begin{pmatrix}1&0\\-\gamma&1\end{pmatrix},
\qquad
M_q=e^{-\gamma T}S M_yS^{-1},
]
e \(\det M_q=e^{-2\gamma T}\), uma raiz antiperiódica com multiplicador dominante \(-1\) implica que o outro multiplicador amortecido é \(-e^{-2\gamma T}\). Portanto,
[
\operatorname{tr}M_q+1+e^{-2\gamma T}=0,
\qquad
\operatorname{tr}M_y+2\cosh(\gamma T)=0.
]

## Protocolo

O verificador `verificadores/C1_validacao_antiperiodica_conjugacao_gamma003.py` integrou independentemente as matrizes fundamentais das duas equações nas dez raízes estritas obtidas no refinamento anterior. Foram auditados: conjugação matricial, os dois resíduos de traço, identidade de Liouville e concordância dos autovalores com os valores analiticamente esperados.

## Resultados

CI 49820348468 aprovada. Foram processadas dez raízes (duas por amplitude, cinco amplitudes). Os máximos reportados foram:

| Diagnóstico | Resíduo máximo |
|---|---:|
| Conjugação matricial | \(6,217\times10^{-15}\) |
| Traços antiperiódicos | \(8,438\times10^{-15}\) |
| Liouville | \(3,553\times10^{-15}\) |
| Autovalores esperados | \(7,327\times10^{-15}\) |

Os dez pontos satisfizeram os testes com margens muito inferiores aos limites configurados no verificador. A integração transformada também recuperou os multiplicadores previstos \(-e^{\gamma T}\) e \(-e^{-\gamma T}\), antes do fator escalar de amortecimento.

## Interpretação

A concordância independente confirma numericamente, para as dez raízes específicas, a equivalência entre as duas representações da monodromia e a condição escalar de traço para neutralidade antiperiódica. Isso fortalece a classificação local dessas raízes como cruzamentos em que o multiplicador dominante é \(-1\).

## Limitações

- A validação cobre somente as dez raízes já localizadas e refinadas.
- Não prova completude global da fronteira neutra, nem exclui tangências, raízes múltiplas ou componentes fora da janela amostrada.
- A precisão numérica observada não substitui uma prova analítica de existência e unicidade das raízes.

## Próximo passo

Usar a função escalar
[
F(\varepsilon,\Omega)=\operatorname{tr}M_q(T;\varepsilon,\Omega)+1+e^{-2\gamma T}
]
para estimar as sensibilidades locais das fronteiras por diferenças finitas convergentes e comparar
\(d\Omega_\pm/d\varepsilon=-F_\varepsilon/F_\Omega\) com as inclinações secantes já medidas. A análise deverá controlar passo de diferenças, tolerância de integração e erro de localização das raízes; não extrapolar para uma classificação global.
