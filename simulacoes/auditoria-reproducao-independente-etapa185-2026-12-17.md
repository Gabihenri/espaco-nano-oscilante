# Auditoria independente de reprodução — Etapa 185

**Data:** 17/12/2026  
**Escopo:** reprodução numérica independente do benchmark espectral e dos quatro critérios de teste.

## 1. Método

O código do repositório foi inspecionado e reproduzido em ambiente Python com NumPy e SciPy. A matriz de derivação espectral, o operador conservativo
\[
A_h=W^{-1}(-D^T K D),
\quad W=\operatorname{diag}(e^{3\phi}),
\quad K=\operatorname{diag}(e^\phi),
\]
e a evolução por scipy.sparse.linalg.expm_multiply foram reimplementados a partir do script versionado.

## 2. Reprodução dos quatro testes

Os quatro critérios do arquivo de testes foram executados novamente:

1. autoadjunção ponderada e conservação da massa ponderada;
2. razão de erro ao reduzir \(\varepsilon\) pela metade;
3. estabilidade entre \(N=64\) e \(N=128\);
4. presença dos modos laterais.

**Resultado nesta reprodução:** 4/4 critérios aprovados.

Valores de controle para \((N,\varepsilon,q,k,s)=(64,0.02,3,2,0.03)\):
- razão entre erros para \(\varepsilon=0.04\) e \(0.02\): \(4.0008860079\);
- diferença relativa do erro entre \(N=64\) e \(N=128\): \(1.88997\times10^{-11}\);
- coeficiente do modo \(q-k=1\): \(0.006212602780\);
- coeficiente do modo central \(q=3\): \(0.763318260222\);
- coeficiente do modo \(q+k=5\): \(0.002182617604\).

## 3. Varredura de resolução

Para \(\varepsilon=0.02\), a reprodução em \(N=64,96,128,192\) confirmou:

| \((q,k,s)\) | Erro relativo |
|---|---:|
| (3,2,0.03) | \(1.25624645\times10^{-4}\) |
| (4,1,0.02) | \(1.15738461\times10^{-4}\) |
| (5,3,0.01) | \(1.14026661\times10^{-4}\) |

As variações entre as resoluções foram inferiores a \(1.4\times10^{-10}\) em termos relativos para esses três casos. A deriva da massa ponderada permaneceu abaixo de \(8.3\times10^{-15}\); o defeito de autoadjunção permaneceu abaixo de \(1.5\times10^{-16}\).

## 4. Conclusão e limites

A reprodução independente confirma a estabilidade numérica dos casos de baixa frequência testados e a escala quadrática do resto da aproximação de primeira ordem. Isso sustenta a implementação e o cálculo reportado, mas não constitui prova analítica de convergência para todos os modos, amplitudes ou parâmetros.

O resultado é matemático-numérico. Não estabelece origem física do parâmetro de difusão \(s\), oscilação métrica nanométrica, solução das equações de Einstein ou backreaction.

## 5. CI remota

O workflow específico da Etapa 185 foi adicionado ao repositório. A consulta aos status e às execuções de workflow não retornou registros para o commit consultado. Portanto, a CI remota permanece **não confirmada**; os quatro critérios acima foram reproduzidos localmente.
