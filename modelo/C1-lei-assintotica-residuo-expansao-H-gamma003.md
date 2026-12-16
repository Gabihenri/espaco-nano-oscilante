# Lei assintótica do resíduo da expansão de cinco termos C1 (γ = 0,03)

## Objetivo

Testar numericamente a ordem assintótica do resíduo após truncar a expansão local da dobra em \(Hs^5\), separando os dois ramos e as três configurações DOP853.

## Previsão formal

Com \(s=\sqrt{\delta}\) e

\[
x_\sigma=\Omega_\sigma-\Omega_c
=\sigma Cs+Ds^2+\sigma Es^3+Gs^4+\sigma Hs^5+O(s^6),
\]

o resíduo absoluto esperado é

\[
|x_\sigma-x_\sigma^{(5)}|=O(s^6)=O(\delta^3).
\]

Como o erro relativo é normalizado por \(Cs\), prevê-se

\[
E_{\rm rel}=\frac{|x_\sigma-x_\sigma^{(5)}|}{C\sqrt{\delta}}
=O(\delta^{5/2}).
\]

Esses expoentes são previsões da expansão local formal; o experimento numérico não os transforma em teorema.

## Protocolo computacional

- Recalcular \((\varepsilon_c,\Omega_c,C,D,E,G,H)\) por sensibilidades variacionais em cada uma das três configurações.
- Localizar as raízes diretas de \(F(\varepsilon_c+\delta,\Omega)=0\) nos dois ramos para os 15 valores de \(\delta\) da validação densa, totalizando 90 raízes.
- Calcular erros absoluto e relativo por ramo e configuração.
- Ajustar inclinações log-log separadamente em cada ramo/configuração, usando como faixa principal \(\delta\ge5\times10^{-4}\), para reduzir a influência do piso numérico.
- Medir a dispersão entre configurações em cada \(\delta\), como diagnóstico operacional de contaminação numérica.
- Verificar deriva do ponto crítico, coeficientes, raízes e identidade de Liouville.

## Critérios e limitações

A banda operacional de aceitação das inclinações é 2,65–3,35 para o erro absoluto e 2,15–2,85 para o erro relativo. Ela é um critério de robustez do teste, não uma estimativa rigorosa de incerteza estatística.

A dispersão entre configurações é usada como indicador de sensibilidade ao método numérico, não como limite certificado do erro. Ajustes em malha finita podem misturar termos de ordem superior e piso numérico.

Não se reivindica prova intervalar, raio rigoroso de convergência, analiticidade global nem completude das raízes.

## Resultado computacional

CI 49870917385 aprovada (job 153680577354), commit testado `5c52c58c6012477c93b6f76d1f6ca8be9110ddd9`. Foram auditadas 90 raízes diretas, em três configurações DOP853, 15 valores de \(\delta\) e dois ramos.

Coeficientes reproduzidos: \(C=0{,}05725133012512\), \(D=-0{,}08995695476375\), \(E=0{,}09524954217961\), \(G=-0{,}08270241182835\), \(H=0{,}06866250048427\). Na faixa \(\delta\ge5\times10^{-4}\), as inclinações absolutas foram 3,0652–3,0695 no ramo negativo e 2,9272–2,9304 no positivo; as relativas foram 2,5652–2,5695 e 2,4272–2,4304, respectivamente. Compatibilidade numérica com os expoentes formais 3 e 2,5.

Deriva relativa máxima dos coeficientes: \(6{,}14\times10^{-14}\); deriva máxima das raízes: \(6{,}32\times10^{-14}\); resíduo máximo de Liouville: \(7{,}33\times10^{-15}\).

## Interpretação e limites

O resultado sustenta a tendência assintótica na faixa testada, com diferença sistemática entre ramos. Regressões em malha finita não provam as ordens no limite, nem convergência da série, raio rigoroso, analiticidade global ou completude das raízes. A dispersão entre configurações é diagnóstico de sensibilidade, não certificado de erro.
