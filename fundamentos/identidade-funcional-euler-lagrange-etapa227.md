# Identidade funcional de Euler–Lagrange para resíduos proporcionais às EOM — Etapa 227

## 1. Questão

A Etapa 226 mostrou que as equações de fundo, isoladamente, não eliminam o resíduo estático. A Etapa 224, por sua vez, identificou uma diferença em \(\dot B\) proporcional à EOM do modo no slot de shift. Falta distinguir três afirmações que não são equivalentes:

1. uma densidade lagrangiana é nula quando as EOM antigas são satisfeitas;
2. sua derivada funcional é nula nas mesmas configurações;
3. duas ações estão relacionadas por redefinição local e invertível dos campos, mais fronteira.

A Etapa 227 deriva uma identidade funcional exata para organizar essa distinção. O cálculo é um lema variacional geral, testado em um sistema de dois osciladores; não afirma ainda que o resíduo cosmológico completo tenha a forma requerida.

## 2. Convenções e identidade

Seja \(S_0[\phi]=\int L_0\) e defina
\[
E_i=\frac{\partial L_0}{\partial\phi_i}
-\frac{d}{dt}\frac{\partial L_0}{\partial\dot\phi_i}.
\]
Considere uma correção
\[
\Delta L=F_i(\phi,\dot\phi,t)E_i+\frac{dJ}{dt},
\]
com soma sobre \(i\). Para a derivada de Euler–Lagrange em relação a \(\phi_j\), a regra do produto funcional fornece
\[
\boxed{
\frac{\delta}{\delta\phi_j}(F_iE_i)
=\left(\frac{\partial F_i}{\partial\phi_j}
-\frac{d}{dt}\circ\frac{\partial F_i}{\partial\dot\phi_j}\right)E_i
+\left(\frac{\delta E_i}{\delta\phi_j}\right)^\dagger F_i.
}
\]
O símbolo \(\dagger\) indica o operador formalmente adjunto após integração por partes. Como \(E_i\) deriva de uma ação, seu operador de linearização é o Hessiano funcional de \(S_0\), simétrico sob condições de fronteira que eliminem os termos de contorno pertinentes. Portanto, o segundo termo pode ser reescrito usando a simetria do Hessiano, mas não deve ser descartado.

O termo \(dJ/dt\) tem derivada funcional nula no interior do domínio, desde que as variações de fronteira sejam fixadas. Se a fronteira não for fixada, seus dados devem ser mantidos explicitamente.

## 3. Demonstração no oscilador duplo

Escolha
\[
L_0=\frac12\sum_{i=1}^2(\dot q_i^2-\omega^2q_i^2),
\qquad E_i=-\ddot q_i-\omega^2q_i.
\]
Para funções locais não triviais
\[
F_1=q_1\dot q_2+tq_2,\qquad
F_2=\dot q_1q_2+tq_1,
\]
e \(J=q_1\dot q_2+q_2\dot q_1\), o verificador calcula a derivada de Euler–Lagrange de
\[
\Delta L=F_1E_1+F_2E_2+\dot J
\]
sem impor \(E_i=0\). Ele compara o resultado com a soma do operador adjunto de \(F_i\) aplicado a \(E_i\) e do Hessiano de \(S_0\) aplicado a \(F_i\).

A identidade é verificada exatamente por simplificação simbólica para ambos os campos. Um teste adicional confirma que, embora \(F_iE_i\) se anule na camada de movimento antiga, sua derivada funcional não precisa se anular nessa mesma camada: o termo Hessiano permanece.

## 4. Consequência para a comparação ADM–ação

A identidade da Etapa 224,
\[
\Delta_{\rm off-on}\dot B
=-\sum_{\mathbf g+\mathbf r+\mathbf s=0}
\frac{a^3\alpha_{\mathbf r}\dot{\bar\phi}}
{8Hs^2}(e_{ij}s_is_j)\,\mathcal E_s,
\]
identifica um termo proporcional à EOM na expressão da fonte. Ela não basta, sozinha, para concluir que a diferença entre as ações seja uma divergência total ou uma redefinição de campo. Para isso, é necessário reconstruir a densidade residual completa e verificar simultaneamente:
- os coeficientes \(F_i\) para todos os campos e modos;
- a identidade de Euler–Lagrange da diferença;
- a simetria do Hessiano e as condições de contorno;
- a invertibilidade perturbativa da transformação de campos, se uma redefinição for invocada.

O resíduo estático \(\Delta_A\) da Etapa 225 ainda precisa ser combinado com o bloco derivativo e com as restrições. Não se pode inferir seus coeficientes \(F_i\) apenas a partir de um coeficiente não nulo de \(\dot Q_p\dot Q_q\).

## 5. Resultado e classificação

**Demonstrado:** a identidade funcional acima, no sistema de dois osciladores e para os \(F_i\) explicitados; derivadas funcionais de termos \(F_iE_i\) contêm tanto termos proporcionais às EOM quanto termos do Hessiano.

**Demonstrado sob condições de fronteira fixas:** uma divergência temporal pura não contribui às E-L bulk.

**Em aberto:** a decomposição do resíduo cosmológico completo na forma \(F_i\mathcal E_i+\nabla_\mu J^\mu\), para os modos escalares e tensoriais relevantes. Nenhuma equivalência das ações ADM e variacional é reivindicada nesta etapa.

## 6. Reprodução

Execute: python verificadores/identidade-funcional-euler-lagrange-etapa227.py

O workflow correspondente executa quatro testes simbólicos. Não há ajuste numérico, aproximação slow-roll ou uso das EOM cosmológicas para forçar o resultado.
