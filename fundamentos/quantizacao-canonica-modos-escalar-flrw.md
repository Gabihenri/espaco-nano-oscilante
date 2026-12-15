# Quantização canônica e teste adiabático dos modos escalares

**Data:** 15/12/2026  
**Natureza:** construção canônica e verificação numérica em um modelo de referência de um campo escalar canônico em FLRW plano, com \(V(\chi)=\chi^2/2\). Não é ainda uma quantização do mecanismo nano-oscilante.  
**Unidades:** \(M_{\rm Pl}=m=1\), \(c=1\), assinatura \((-+++)\).

## 1. Da perturbação clássica ao modo canônico

Na fatia espacialmente plana, a perturbação de campo \(Q\) é regular nos pontos de retorno \(\dot\chi=0\). Para um campo canônico minimamente acoplado, a ação quadrática reduzida pode ser escrita
\[
S_Q^{(2)}=\frac12\int dt\,d^3x\,a^3
\left[\dot Q^2-\frac{(\nabla Q)^2}{a^2}-M_Q^2Q^2\right],
\]
com
\[
M_Q^2=V_{,\chi\chi}
-\frac{1}{M_{\rm Pl}^2a^3}
\frac{d}{dt}\left(\frac{a^3\dot\chi^2}{H}\right).
\]
Introduzimos tempo conforme \(d\tau=dt/a\) e variável canônica \(v=aQ\). Após integração por partes, desprezando o termo de fronteira,
\[
S_v^{(2)}=\frac12\int d\tau\,d^3x
\left[(v')^2-(\nabla v)^2+
\left(\frac{a''}{a}-a^2M_Q^2\right)v^2\right].
\]
Logo,
\[
v_k''+\Omega_k^2(\tau)v_k=0,\qquad
\Omega_k^2=k^2+a^2M_Q^2-\frac{a''}{a},
\]
e
\[
\frac{a''}{a}=a^2(2H^2+\dot H).
\]
O momento canônico é \(\pi_{v,k}=v_k'\).

## 2. Quantização e Wronskiano

Promovemos \(v\) a operador e escrevemos, em uma caixa ou no contínuo com a normalização de Fourier correspondente,
\[
\hat v(\tau,\mathbf x)=\int\frac{d^3k}{(2\pi)^{3/2}}
\left[\hat a_{\mathbf k}v_k(\tau)e^{i\mathbf k\cdot\mathbf x}
+\hat a_{\mathbf k}^{\dagger}v_k^*(\tau)e^{-i\mathbf k\cdot\mathbf x}\right].
\]
As relações canônicas \([\hat v(\mathbf x),\hat\pi_v(\mathbf y)]=i\delta^3(\mathbf x-\mathbf y)\) exigem
\[
v_kv_k^{*'}-v_k^*v_k'=i.
\]
Para uma equação real \(v_k''+\Omega_k^2v_k=0\), o Wronskiano é constante:
\[
W_k'=v_kv_k^{*''}-v_k^*v_k''=0.
\]
A condição \(W_k=i\) fixa a normalização canônica, mas não escolhe sozinha o estado quântico. Diferentes escolhas de modos normalizados relacionadas por transformações de Bogoliubov representam diferentes estados.

## 3. Aproximação adiabática e escolha inicial

Quando \(\Omega_k^2>0\) e varia lentamente, a aproximação WKB de primeira ordem fornece
\[
v_k(\tau_0)=\frac{1}{\sqrt{2\Omega_0}},\qquad
v_k'(\tau_0)=\left(-i\Omega_0-\frac{\Omega_0'}{2\Omega_0}\right)v_k(\tau_0).
\]
Ela satisfaz \(W_k=i\). O parâmetro diagnóstico adotado é
\[
\epsilon_{\rm ad}=\left|\frac{\Omega_k'}{\Omega_k^2}\right|
=\frac{|(\Omega_k^2)'|}{2(\Omega_k^2)^{3/2}}.
\]
Neste experimento, chamamos de *candidato adiabático inicial* apenas um modo com \(\Omega_0^2>0\) e \(\epsilon_{\rm ad}<0.1\). O corte 0,1 é um critério numérico explícito e convencional, não uma fronteira universal entre estados físicos.

Para as condições de fundo \(a_0=1,\dot\chi_0=0,\chi_0>0\), temos \(H_0=\chi_0/\sqrt6\), \(M_{Q,0}^2=1\), e
\[
\Omega_{k,0}^2=k^2+1-\frac{\chi_0^2}{3},
\]
\[
(\Omega_k^2)'_0
=2H_0-2\sqrt6\,\chi_0-4H_0^3.
\]
A segunda expressão foi obtida diferenciando o potencial efetivo no instante inicial; como \(a_0=1\), derivada conforme e derivada cósmica coincidem nesse instante.

## 4. Diagnóstico inicial

Para \(\chi_0\in\{0.5,1,2,3\}\) e \(k\in\{0,1,3,10\}\):

| \(\chi_0\) | \(k\) | \(\Omega_{k,0}^2\) | \(\epsilon_{\rm ad}(0)\) | Diagnóstico |
|---:|---:|---:|---:|---|
| 0,5 | 0 | 0,916667 | 1,182295 | não adiabático |
| 0,5 | 1 | 1,916667 | 0,391042 | não adiabático |
| 0,5 | 3 | 9,916667 | 0,033227 | candidato |
| 0,5 | 10 | 100,916667 | 0,001024 | candidato |
| 1 | 0 | 0,666667 | 4,000000 | não adiabático |
| 1 | 1 | 1,666667 | 1,011929 | não adiabático |
| 1 | 3 | 9,666667 | 0,072445 | candidato |
| 1 | 10 | 100,666667 | 0,002156 | candidato |
| 2 | 0 | −0,333333 | — | \(\Omega^2\leq0\) |
| 2 | 1 | 0,666667 | 9,500000 | não adiabático |
| 2 | 3 | 8,666667 | 0,202679 | não adiabático |
| 2 | 10 | 99,666667 | 0,005197 | candidato |
| 3 | 0 | −2,000000 | — | \(\Omega^2\leq0\) |
| 3 | 1 | −1,000000 | — | \(\Omega^2\leq0\) |
| 3 | 3 | 7,000000 | 0,529040 | não adiabático |
| 3 | 10 | 98,000000 | 0,010099 | candidato |

Apenas seis dos dezesseis pares satisfazem o corte na superfície inicial \(t=0\). Isso não prova que os outros modos não admitam estados adiabáticos em outro intervalo; significa apenas que não se deve impor a condição WKB nessa superfície para eles usando o critério adotado.

## 5. Verificação do Wronskiano

Para os seis pares candidatos, o script inicializa os modos pela aproximação WKB de primeira ordem e integra simultaneamente fundo e modos até \(t=1\). A equação em tempo cósmico é implementada como
\[
\frac{dv_k}{dt}=\frac{\pi_{v,k}}a,\qquad
\frac{d\pi_{v,k}}{dt}=-\frac{\Omega_k^2}{a}v_k.
\]
O resultado numérico preserva \(\operatorname{Im}(v_k\pi_{v,k}^*)\) no valor unitário com erro absoluto inferior a \(10^{-8}\) nos seis casos. Isso testa a normalização e a conversão entre tempos na implementação, em um intervalo finito.

## 6. Interpretação e limites

1. A quantização canônica determina a normalização Wronskiana, mas não escolhe um estado físico único.
2. O corte adiabático identifica apenas candidatos locais na superfície inicial escolhida.
3. Uma condição WKB em tempo finito não é automaticamente o vácuo de Bunch–Davies; para justificar esse estado seria necessário demonstrar um regime assintótico apropriado e sua compatibilidade com a história cosmológica.
4. Não calculamos espectro de potência renormalizado, retroação quântica, criação de partículas com prescrição completa, nem comparação observacional.
5. Os modos são os do campo escalar canônico de referência. Ainda não foram derivados de uma ação microscópica para o espaço nano-oscilante.
6. O intervalo de verificação do Wronskiano é \(0\leq t\leq1\); isso não é um teste de estabilidade global.

**Conclusão limitada:** a passagem para a variável \(v=aQ\) fornece uma normalização quântica precisa. Para os dados de fundo testados, somente seis dos dezesseis modos são candidatos adiabáticos na superfície inicial sob o corte declarado. O Wronskiano canônico é preservado numericamente nesses casos.

## 7. Reprodutibilidade

Script: [quantizacao_canonica_modos_escalar_flrw.py](../verificadores/quantizacao_canonica_modos_escalar_flrw.py). Dependências: NumPy e SciPy.
