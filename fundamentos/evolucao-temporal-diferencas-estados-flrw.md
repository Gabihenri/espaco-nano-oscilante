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

