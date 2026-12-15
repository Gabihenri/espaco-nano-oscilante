# Decomposição analítica do resíduo ADM–ação e termo de fronteira — Etapa 222

## 1. Pergunta

A discrepância instantânea entre a fonte geométrica ADM e a fonte variacional pode ser separada, sem ajuste numérico, em uma parte que não contém a derivada temporal de B e uma contribuição explicitamente associada à integração por partes temporal?

A etapa faz essa separação e testa a identidade de fronteira. Ela **não** afirma que a parte restante seja proporcional às equações de movimento.

## 2. Identidade ponto a ponto

Com
\[
f(t)=\frac{8\kappa}{a(t)^3},\qquad
S_{\rm ação}=f(A-\dot B),
\]
o resíduo é
\[
\Delta(t)=S_{\rm geom}-S_{\rm ação}
=\underbrace{[S_{\rm geom}-fA]}_{\Delta_0(t)}
+\underbrace{f\dot B}_{\Delta_B(t)}.
\]
Esta é uma decomposição algébrica exata na convenção e nas definições usadas pelos verificadores das Etapas 214–215. \(\Delta_0\) agrupa tudo que não está no termo temporal explícito \(f\dot B\); não é identificado com uma combinação de EOM.

## 3. Integração por partes temporal

Como
\[
\dot f=-3Hf,
\]
segue que
\[
\int_{t_i}^{t_f} f\dot B\,dt
=\left[fB\right]_{t_i}^{t_f}
+3\int_{t_i}^{t_f}HfB\,dt
=\left[\frac{8\kappa B}{a^3}\right]_{t_i}^{t_f}
+24\kappa\int_{t_i}^{t_f}\frac{HB}{a^3}\,dt.
\]
O primeiro termo é a contribuição explícita de fronteira. O segundo é o termo de volume induzido pela integração por partes. Portanto, descartar B nas extremidades ou impor B(t_i)=B(t_f)=0 sem condição variacional justificada altera a comparação integrada.

## 4. Procedimento reproduzível

O verificador verificadores/decomposicao-residuo-fronteira-etapa222.py:
- reconstrói S_geom, A, B e \(\dot B\) pelos kernels publicados;
- calcula \(\Delta_0\), \(\Delta_B\) e \(\Delta\) na mesma malha;
- integra \(f\dot B\) e compara com a soma do termo de fronteira e do termo de volume;
- executa o teste nas tríades planares de 90° e 45°, em \([-3,3]\), sem ajustar coeficientes.

A quadratura trapezoidal introduz erro de discretização; por isso, o teste usa tolerância explícita e não é apresentado como demonstração do limite contínuo.

## 5. Resultado e classificação

A identidade de integração por partes é **demonstrada analiticamente** a partir de \(f=8\kappa a^{-3}\) e \(\dot a/a=H\). A avaliação numérica verifica a implementação e o fechamento dentro da tolerância declarada.

A decomposição não resolve a origem de \(\Delta_0\). Em particular:
- não foi derivada uma representação de \(\Delta_0\) como combinação explícita das EOM escalares ou das restrições;
- não foi demonstrada equivalência funcional completa entre a variação da ação e a equação ADM;
- a identificação física do resíduo permanece em aberto.

## 6. Próximo passo lógico

Para testar uma redução módulo EOM, será necessário obter uma identidade funcional simbólica antes de substituir soluções: variar a ação completa no setor misto, manter independentes os campos perturbativos e só então organizar a diferença em operadores de Euler–Lagrange, divergências totais e termos de fronteira. A presente etapa fornece apenas o controle explícito da divergência temporal associada a B.


## 7. Resultado numérico homologado

A CI \`49672196495\` executou quatro testes, todos aprovados. Na malha \(\Delta t=0.002\), os resultados foram:

| Tríade | \(\int f\dot B\,dt\) | Fronteira \([fB]\) | Volume \(24\kappa\int HB/a^3\,dt\) | Erro relativo |
|---|---:|---:|---:|---:|
| 90° | \(2.56791757\times10^{-8}\) | \(3.53194287\times10^{-9}\) | \(2.21471915\times10^{-8}\) | \(1.6064\times10^{-6}\) |
| 45° | \(-1.24261499\times10^{-8}\) | \(-1.00625133\times10^{-9}\) | \(-1.14199054\times10^{-8}\) | \(5.5152\times10^{-7}\) |

A quadratura trapezoidal confirma numericamente a identidade dentro da tolerância \(2\times10^{-5}\). A parcela de fronteira é não nula nas duas configurações e, portanto, não pode ser descartada sem uma condição de contorno justificada.

Execução: \`49672196495\`; commit testado: \`63b2b9be7df3cbd98ebeddfc3992eebf3a06ea80\`.

## 8. Conclusão restrita

**Verificado:** fechamento ponto a ponto da decomposição; identidade integrada de partes dentro da tolerância numérica; contribuições de fronteira e volume explicitamente não nulas.

**Ainda em aberto:** a natureza de \(\Delta_0\), sua possível redução módulo EOM e a equivalência funcional completa entre as formulações ADM e variacional.
