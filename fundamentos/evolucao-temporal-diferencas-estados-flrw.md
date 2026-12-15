# Evolução temporal das diferenças entre estados quânticos em FLRW

**Modelo:** campo escalar livre, massivo e minimamente acoplado.  
**Fundo prescrito:** \(a(\eta)=\eta^2\), \(m=1\).  
**Intervalo:** \(1\leq\eta\leq2\).  
**Objetivo:** acompanhar \(\Delta\rho(\eta)\) e \(\Delta p(\eta)\) para estados Bogoliubov diferentes, verificar a conservação ao longo do tempo e controlar o refinamento temporal.

## 1. Diferenças sem ambiguidades locais comuns

Para cada modo, os estados são relacionados por:
\[
\widetilde v_k=\alpha_kv_k+\beta_kv_k^*,\quad
\widetilde v'_k=\alpha_kv'_k+\beta_kv_k^{*'},
\]
\[
\beta_k=b e^{-(k/2)^2}e^{i\theta},\quad
\alpha_k=\sqrt{1+|\beta_k|^2}.
\]
Usamos \(b=0.1,0.3\) e \(\theta=0,\pi/2,\pi\).

Como a geometria e os contratermos adiabáticos são idênticos nos dois estados, eles cancelam na diferença. Calculamos diretamente:
\[
\Delta\rho(\eta)=\int dk\,[\rho_{k,\mathrm{estado}}^{ex}
-\rho_{k,\mathrm{ref}}^{ex}],
\]
\[
\Delta p(\eta)=\int dk\,[p_{k,\mathrm{estado}}^{ex}
-p_{k,\mathrm{ref}}^{ex}].
\]
Isso reduz cancelamentos numéricos artificiais entre termos grandes e evita atribuir significado absoluto, independente de esquema, ao tensor do vácuo.

## 2. Conservação

Em tempo conforme, a conservação homogênea é:
\[
\Delta\rho'+3\mathcal H(\Delta\rho+\Delta p)=0,
\qquad \mathcal H=\frac{a'}a=\frac2\eta.
\]
Avaliamos o resíduo por diferenças finitas em duas malhas temporais encaixadas, com 81 e 161 pontos. Os extremos são excluídos da norma de erro porque usam derivadas unilaterais.

## 3. Domínio numérico

- \(K_{\max}=20\), \(\Delta k=0.05\).
- \(\eta\in[1,2]\).
- Malhas temporais: 81 e 161 pontos.
- Integração dos modos: DOP853, com controle canônico do Wronskiano.
- Os mesmos seis estados da análise anterior.

O verificador também compara os valores das grandezas nos pontos comuns das duas malhas.

## 4. Interpretação a ser testada

A conservação é uma identidade esperada para a diferença entre dois estados que evoluem pela mesma equação linear no mesmo fundo. O teste numérico serve para detectar erros de implementação e discretização, não para descobrir uma nova lei física.

A razão \(w_\Delta=\Delta p/\Delta\rho\), quando \(\Delta\rho\neq0\), pode variar no tempo e entre estados. Mesmo se em algum intervalo se aproximar de \(-1\), isso não basta para identificar energia escura: seria necessário um setor físico especificado, retroação semiclassica e confronto com observações.

## 5. Limites

- Estado de referência: dados WKB4 em tempo finito, sem prova de que seja um estado Hadamard exato.
- Perfil gaussiano e amplitudes Bogoliubov escolhidos como experimento, não derivados de mecanismo microscópico.
- Fundo \(a(\eta)=\eta^2\) prescrito, não solução da equação semiclassica com esses estados.
- Não há ainda ação covariante do setor nano-oscilante nem conexão com uma escala nanométrica física.


## 6. Resultados e auditoria

A execução final da CI **49635378878** foi aprovada: [GitHub Actions](https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49635378878).

A derivada temporal da densidade foi calculada analiticamente a partir da equação modal:
\[
q_k=v_k'-\mathcal H v_k,\qquad
q_k'=v_k''-\mathcal H'v_k-\mathcal H v_k',
\]
\[
v_k''=-\left(k^2+\eta^4-\frac{2}{\eta^2}\right)v_k.
\]
Com essa derivada, o maior resíduo relativo da conservação integrada, entre os seis estados e todo o intervalo, foi:
\[
\max\frac{|\Delta\rho'+3\mathcal H(\Delta\rho+\Delta p)|}
{\max(|\Delta\rho'|,|3\mathcal H(\Delta\rho+\Delta p)|,10^{-14})}
=8.665\times10^{-12}.
\]
O erro máximo do Wronskiano foi \(1.257\times10^{-13}\).

Como diagnóstico, a derivada por diferenças finitas centrais apresentou resíduo relativo máximo de \(2.227\times10^{-1}\) na malha de 81 pontos e \(5.566\times10^{-2}\) na de 161 pontos. A redução é compatível com o erro de diferenciação, mas esse diagnóstico não foi usado como prova de conservação: a validação final usa a derivada analítica dos modos.

A integração modal também foi repetida com tolerâncias \(2\times10^{-11}\) e \(2\times10^{-12}\). As diferenças nas grandezas integradas ficaram abaixo da precisão exibida pelo relatório (impressas como zero). As malhas temporais encaixadas avaliam a mesma solução densa nos pontos comuns; isso é consistência de amostragem, não uma integração independente.

Valores ilustrativos para \(b=0.1,\theta=0\):
| \(\eta\) | \(\Delta\rho\) | \(\Delta p\) |
|---:|---:|---:|
| 1.0 | \(+2.853006\times10^{-2}\) | \(-7.973950\times10^{-3}\) |
| 1.2 | \(+8.648711\times10^{-3}\) | \(+4.146155\times10^{-3}\) |
| 1.5 | \(+1.501306\times10^{-4}\) | \(+1.540553\times10^{-3}\) |
| 2.0 | \(-3.542048\times10^{-5}\) | \(-1.414752\times10^{-4}\) |

As diferenças podem diminuir e mudar de sinal ao longo da evolução. A razão \(w_\Delta=\Delta p/\Delta\rho\) torna-se numericamente mal condicionada quando \(\Delta\rho\) se aproxima de zero; não deve ser interpretada como equação de estado física nesses pontos. Nos seis casos examinados, não há comportamento persistente universal \(w_\Delta=-1\).

A primeira execução da CI falhou porque o critério de conservação usava uma derivada por diferenças finitas cuja precisão era insuficiente. A correção foi metodológica: derivar \(\rho'\) diretamente das equações dos modos e manter a diferença finita apenas como diagnóstico. A CI final acima passou sem relaxar a identidade física.
