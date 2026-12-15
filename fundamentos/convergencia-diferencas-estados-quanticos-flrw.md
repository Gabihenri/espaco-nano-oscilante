# Convergência das diferenças entre estados quânticos em FLRW

**Modelo:** escalar livre, massivo e minimamente acoplado.  
**Fundo:** \(a(\eta)=\eta^2\), \(m=1\), avaliação em \(\eta_*=1.2\).  
**Referência:** dados WKB4 em tempo finito em \(\eta_0=1\).  
**Objetivo:** verificar se as diferenças entre estados sobrevivem ao refinamento da malha de momentos e ao aumento do corte UV.

## 1. Estratégia de isolamento

Os estados excitados são:
\[
\widetilde v_k=\alpha_kv_k+\beta_kv_k^*,\quad
\alpha_k=\sqrt{1+|\beta_k|^2},\quad
\beta_k=b e^{-(k/2)^2}e^{i\theta}.
\]
Foram mantidos os seis pares \(b\in\{0.1,0.3\}\), \(\theta\in\{0,\pi/2,\pi\}\).

Em cada \(k\), o integrando renormalizado é o integrando exato menos o mesmo contratermo adiabático. Ao subtrair dois estados, o contratermo comum cancela ponto a ponto:
\[
\Delta\rho_{A-B}=
\int dk\,(\rho_{k,A}^{\rm ex}-\rho_{k,B}^{\rm ex}),
\quad
\Delta p_{A-B}=
\int dk\,(p_{k,A}^{\rm ex}-p_{k,B}^{\rm ex}).
\]
Isso isola a diferença de estado e evita confundir a convergência dessa diferença com a dependência de esquema do valor absoluto do vácuo.

## 2. Refinamento da malha

Com \(K_{\max}=20\), foram usadas:
\[
\Delta k=0.1,\quad0.05,\quad0.025.
\]
A integração dos modos foi repetida para cada malha; as seis diferenças \(\Delta\rho,\Delta p\) foram recalculadas e comparadas com a malha mais fina.

O critério de auditoria é que o erro relativo da malha nominal \(\Delta k=0.05\), em relação a \(\Delta k=0.025\), não exceda \(2\times10^{-3}\) para nenhum dos doze observáveis (seis estados, densidade e pressão).

## 3. Refinamento do corte UV

Em uma execução independente com \(K_{\max}=40\) e \(\Delta k=0.05\), as integrais parciais foram avaliadas em:
\[
K=12,16,20,24,32,40.
\]
Como \(k_c=2\), o maior perfil de excitação satisfaz:
\[
|\beta_{12}|=0.3e^{-36}\simeq 6.98\times10^{-17}.
\]
Assim, espera-se que a diferença entre estados já esteja saturada antes de \(K=12\). O teste numérico exige que a maior diferença relativa entre cada corte \(K<40\) e \(K=40\) seja inferior a \(2\times10^{-6}\).

## 4. Interpretação

Se os dois controles passarem, a dependência do estado não será um artefato grosseiro do corte ou da quadratura usada neste exemplo. Isso não transforma as diferenças em uma previsão cosmológica universal: elas ainda dependem do estado físico escolhido e do fundo prescrito.

A diferença entre estados cancela os contratermos locais comuns, mas não fixa os acoplamentos gravitacionais nem torna o valor absoluto de \(\langle T_{\mu\nu}\rangle_{\rm ren}\) independente de esquema.

## 5. Limites

- A referência continua sendo WKB4 em tempo finito; não foi provado que seja um estado Hadamard exato.
- Não há demonstração de retroação semiclassica autoconsistente.
- Não há ação covariante do setor nano-oscilante.
- Os limites numéricos testam apenas o fundo, massa, perfil gaussiano e parâmetros indicados.


## 6. Resultados e CI

A execução final **49634486670** foi aprovada: [GitHub Actions](https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49634486670).

Na malha mais fina \(K=20,\Delta k=0.025\), as diferenças estado–referência foram:

| \(b\) | \(\theta\) | \(\Delta\rho\) | \(\Delta p\) |
|---:|---:|---:|---:|
| 0.1 | \(0\) | \(+8.648686\times10^{-3}\) | \(+4.146104\times10^{-3}\) |
| 0.1 | \(\pi/2\) | \(+1.468253\times10^{-3}\) | \(+8.880219\times10^{-3}\) |
| 0.1 | \(\pi\) | \(-7.729165\times10^{-3}\) | \(-3.766597\times10^{-3}\) |
| 0.3 | \(0\) | \(+2.882000\times10^{-2}\) | \(+1.360112\times10^{-2}\) |
| 0.3 | \(\pi/2\) | \(+7.192793\times10^{-3}\) | \(+2.793306\times10^{-2}\) |
| 0.3 | \(\pi\) | \(-2.054431\times10^{-2}\) | \(-1.018555\times10^{-2}\) |

O maior erro relativo da malha nominal \(\Delta k=0.05\), comparada à malha \(\Delta k=0.025\), foi \(1.385\times10^{-5}\), abaixo do limite \(2\times10^{-3}\). O maior erro da malha mais grosseira \(\Delta k=0.1\) foi \(1.131\times10^{-4}\).

Para os cortes \(K=12,16,20,24,32\), comparados a \(K=40\), a maior diferença relativa entre todos os estados e componentes foi \(1.786\times10^{-15}\) (em \(K=12\)). O perfil de excitação no corte 12 vale:
\[
|\beta_{12}|_{\max}=0.3e^{-36}\simeq6.98\times10^{-17}.
\]
Os Wronskianos tiveram erro máximo da ordem de \(2.44\times10^{-15}\).

A primeira execução da CI falhou antes de executar o cálculo, por erro de sintaxe na formatação de uma mensagem do verificador. O erro foi corrigido; a execução final acima executou todos os controles e passou. Isso foi falha de instrumentação, não divergência numérica.
