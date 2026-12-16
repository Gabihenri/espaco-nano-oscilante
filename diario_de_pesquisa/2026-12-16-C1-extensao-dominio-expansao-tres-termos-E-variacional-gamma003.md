# Extensão do domínio da expansão de três termos com E variacional — C1, γ = 0,03

**Data:** 16/12/2026  
**CI:** [49842424040](https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49842424040) — aprovada  
**Commit testado:** `947efe5fdff8642201f653a1aa9e1580e572f274`

## Pergunta

Até que distância da dobra crítica a expansão local
\[
\Omega_\pm-\Omega_c=\pm C\sqrt{\delta}+D\delta\pm E\delta^{3/2}+O(\delta^2),
\qquad \delta=\varepsilon-\varepsilon_c,
\]
mantém precisão numérica controlada, usando o coeficiente (E) obtido por derivação variacional?

## Protocolo

Foram testados sete valores:
\[
\delta\in\{10^{-4},1{,}5\times10^{-4},2\times10^{-4},3\times10^{-4},
5\times10^{-4},7{,}5\times10^{-4},10^{-3}\}.
\]
Para cada valor, localizaram-se diretamente as duas raízes da função de traço (F(\varepsilon,\Omega)=0), em três configurações DOP853: 42 raízes no total. Compararam-se as expansões de um, dois e três termos, verificando o resíduo de (F), a identidade de Liouville e a deriva das raízes entre configurações.

Coeficientes fixados a partir da derivação variacional anterior:
- \(\varepsilon_c=0{,}712075729483376\);
- \(\Omega_c=0{,}638124856774670\);
- \(C=0{,}05725133012512\);
- \(D=-0{,}08995695476375\);
- \(E=0{,}09524954217961\).

## Resultados homologados

A CI 49842424040 concluiu com sucesso. Resumo agregado:
- 42 raízes diretas, 7 valores de \(\delta\), 2 ramos e 3 configurações;
- maior erro relativo da expansão de três termos, normalizado pela semilargura \(C\sqrt{\delta}\): \(4{,}686793\times10^{-5}\);
- maior erro absoluto da expansão de três termos: \(3{,}096907\times10^{-6}\);
- maior erro absoluto da expansão de dois termos: \(8{,}485186\times10^{-5}\);
- maior erro absoluto da expansão de um termo: \(9{,}305386\times10^{-5}\);
- ganho máximo de precisão da expansão de três termos frente à de dois termos: fator \(36{,}49781\);
- deriva máxima das raízes entre as três configurações: \(1{,}609823\times10^{-14}\);
- erro máximo de Liouville: \(4{,}329870\times10^{-15}\);
- resíduos de \(F\) nas raízes da ordem de \(10^{-15}\).

O maior erro relativo de três termos ocorreu no ramo esquerdo em \(\delta=10^{-3}\), com \(4{,}686793\times10^{-5}\). No ramo direito, para o mesmo \(\delta\), o erro foi \(4{,}447216\times10^{-5}\). Em \(\delta=10^{-4}\), os erros relativos foram aproximadamente \(1{,}4565\times10^{-6}\) e \(1{,}4325\times10^{-6}\), respectivamente.

## Interpretação

A expansão com (E) variacional mantém erro relativo abaixo de \(5\times10^{-5}\) em toda a faixa amostrada, até \(\delta=10^{-3}\). A melhoria em relação à expansão de dois termos permanece substancial, embora o erro de truncamento cresça com \(\delta\).

O resultado amplia a faixa de validação numérica anterior (até \(10^{-4}\)) por uma ordem de grandeza. Não é uma prova de convergência da série, não fornece raio matemático de convergência e não exclui comportamento diferente fora dos sete valores amostrados. As três configurações DOP853 medem estabilidade numérica, não constituem prova intervalar.

## Artefatos

- Verificador: [`C1_extensao_dominio_expansao_tres_termos_E_variacional_gamma003.py`](../verificadores/C1_extensao_dominio_expansao_tres_termos_E_variacional_gamma003.py)
- Workflow: [`C1-extensao-dominio-expansao-tres-termos-E-variacional-gamma003.yml`](../.github/workflows/C1-extensao-dominio-expansao-tres-termos-E-variacional-gamma003.yml)

## Próximo passo

Derivar cuidadosamente o coeficiente de ordem \(\delta^2\) da expansão dos dois ramos, que é comum a ambos na forma normal, por sensibilidades variacionais de ordem superior. A fórmula deve ser obtida e conferida simbolicamente antes de implementar o verificador. Manter separada essa conclusão do problema cosmológico: esta homologação diz respeito apenas ao oscilador C1 amortecido com \(\gamma=0{,}03\), não demonstra compatibilidade FLRW nem equivalência entre a formulação ADM completa e a ação cúbica.
