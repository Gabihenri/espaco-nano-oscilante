# Validação densa da expansão de cinco termos com H na dobra C1 (γ = 0,03)

**Data:** 16/12/2026  
**CI:** [49861561149](https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49861561149) — conclusão `success`  
**Commit testado:** `7d9a614eb6890802e51dfcebe8c9c4c8fe6b8ff8`  
**Verificador:** `verificadores/C1_validacao_densa_expansao_cinco_termos_H_gamma003.py`

## Pergunta

A inclusão do coeficiente (H), obtido por sensibilidades variacionais até ordem total seis, melhora de modo estável a aproximação das duas raízes da condição de neutralidade da dobra C1 quando ampliamos a malha até \(\delta=2\times10^{-3}\)?

## Protocolo

- Modelo amortecido com \(\gamma=0,03\), função de traço e identidade de Liouville.
- 15 amplitudes \(\delta\in\{10^{-4},1,5\times10^{-4},2\times10^{-4},3\times10^{-4},4\times10^{-4},5\times10^{-4},6,5\times10^{-4},7,5\times10^{-4},9\times10^{-4},10^{-3},1,2\times10^{-3},1,4\times10^{-3},1,6\times10^{-3},1,8\times10^{-3},2\times10^{-3}\}\).
- Dois ramos da dobra e três configurações DOP853.
- Total de 90 raízes diretas, comparando aproximações de quatro e cinco termos.
- Recalcular ponto crítico e coeficientes em cada configuração; controlar deriva do ponto, coeficientes, raízes e determinante.

## Resultados homologados

A CI terminou com sucesso. Os logs registram:

\[
\varepsilon_c=0,71207572948338,\qquad
\Omega_c=0,638124856774670,
\]
\[
C=0,05725133012512,\quad
D=-0,08995695476375,\quad
E=0,09524954217961,
\]
\[
G=-0,08270241182835,\qquad
\boxed{H=0,06866250048427}.
\]

| Diagnóstico | Resultado |
|---|---:|
| Raízes diretas | 90 |
| Deriva máxima do ponto crítico | \(1,221245\times10^{-14}\) |
| Deriva relativa máxima dos coeficientes | \(6,139533\times10^{-14}\) |
| Erro relativo normalizado máximo com cinco termos | \(7,211154\times10^{-8}\) |
| Erro absoluto máximo com quatro termos | \(1,240865\times10^{-8}\) |
| Erro absoluto máximo com cinco termos | \(1,846313\times10^{-10}\) |
| Ganho no erro absoluto máximo | 67,20773 vezes |
| Deriva máxima das raízes entre configurações | \(3,541611\times10^{-14}\) |
| Resíduo máximo de Liouville | \(7,216450\times10^{-15}\) |

Os resíduos de \(F\) nas raízes diretas ficaram na ordem de \(10^{-15}\). O maior erro relativo normalizado da expansão de cinco termos ocorreu em \(\delta=2\times10^{-3}\), no ramo negativo.

## Interpretação

A validação confirma numericamente, na malha finita especificada, que o termo \(Hs^5\) melhora a aproximação de quatro termos em todos os controles agregados, reduzindo o erro absoluto máximo por fator aproximado de 67,2. O valor de H concorda com a derivação variacional anterior.

## Limitações

- A CI valida o código e os testes implementados; não é uma prova intervalar.
- A malha até \(\delta=2\times10^{-3}\) não determina raio rigoroso de convergência.
- Não demonstra completude global das raízes nem comportamento fora do domínio testado.
- Os resultados referem-se ao modelo de Floquet amortecido C1, não constituem por si só uma demonstração física/cosmológica do mecanismo nano-oscilante.

## Próximo passo

Investigar a lei de escala do resíduo truncado ao longo de \(\delta\), com análise separada por ramo e comparação com a ordem assintótica esperada, sem inferir raio de convergência a partir de uma regressão finita.
