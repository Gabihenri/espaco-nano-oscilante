# Livro de compatibilidade dos blocos estático A e derivativo B — Etapa 229

## 1. Pergunta

As auditorias das Etapas 224–228 permitem combinar imediatamente o resíduo estático A com a diferença off-shell/on-shell da derivada temporal de B em um único funcional residual? Esta etapa organiza os resultados já obtidos e testa a consistência algébrica dos canais, sem preencher lacunas por hipótese.

## 2. Dados herdados e convenções

Da Etapa 224, para as duas tríades de Fourier usadas como controles, a diferença na derivada do bloco B é:

Geometria de 90°:
\[
\Delta_{\rm off-on}\dot B_{90}
=-\frac{a^3\kappa\dot{\bar\phi}^{\,2}}{8H^2}
(\mathcal E_p Q_q-\mathcal E_q Q_p).
\]

Geometria de 45°:
\[
\Delta_{\rm off-on}\dot B_{45}
=-\frac{a^3\kappa\dot{\bar\phi}^{\,2}}{8H^2}
\mathcal E_p Q_q.
\]

A ausência do canal \(\mathcal E_q Q_p\) na segunda geometria decorre da projeção TT, conforme a enumeração de tríades assinadas da Etapa 224. Aqui \(\mathcal E_k\) mantém a convenção de sinal definida naquela etapa.

Da Etapa 226, depois das restrições lineares e das equações de fundo, o coeficiente do monômio de velocidades independentes no resíduo estático é:

\[
C_{11}^{90}=-\frac{\sqrt2\kappa^2\dot{\bar\phi}^{\,2}}{8H^2},
\qquad
C_{11}^{45}=-\frac{\sqrt2\kappa^2\dot{\bar\phi}^{\,2}}{16H^2}.
\]

Assim, para \(H\ne0\) e \(\dot{\bar\phi}\ne0\), os dois coeficientes estáticos são não nulos; o valor de 45° é metade do de 90°.

## 3. Livro de compatibilidade

| Bloco | Objeto efetivamente auditado | Estrutura que sobrevive | O que falta |
|---|---|---|---|
| B (Etapa 224) | Diferença off-shell/on-shell de \(\dot B\) | Combinação linear das EOM escalares nos slots de shift | Integrar/reconstruir o funcional temporal completo e tratar fronteiras |
| B isolado (Etapa 228) | Canal representativo \(C_{rs}\mathcal E_s\) | Termo bulk + derivada total explícita; variação funcional não trivial | Somar todos os canais com seus coeficientes e demais termos |
| A (Etapas 225–226) | Resíduo estático geométrico menos variacional | Coeficiente \(\dot Q_p\dot Q_q\) não nulo após as substituições consideradas | Testar EOM perturbativas, Hessiano funcional e redefinições de campo |
| Identidade funcional (Etapa 227) | Lema variacional geral | Um termo \(F_iE_i\) pode ter derivada funcional não nula | Identificar os \(F_i\) reais do funcional cosmológico residual |

O verificador da etapa testa as duas expressões reduzidas de B, os slots de EOM que aparecem em cada geometria, os dois coeficientes \(C_{11}\) e a razão exata \(C_{11}^{45}/C_{11}^{90}=1/2\).

## 4. Por que ainda não se pode somar A e B como se fossem um único resíduo

O objeto da Etapa 224 é uma diferença em uma derivada temporal, \(\Delta\dot B\), enquanto \(\Delta_A\) é uma diferença entre blocos estáticos de kernels. A Etapa 228 mostra como um canal proporcional a uma EOM pode ser integrado por partes, mas não fornece a soma completa de todos os canais nem os termos de fronteira globais.

Portanto, somar diretamente as fórmulas de A e \(\Delta\dot B\) seria misturar objetos de papéis variacionais distintos. Antes de qualquer comparação funcional é necessário:
1. reconstruir o funcional temporal cujo termo derivado é B, com sua normalização e limites de integração;
2. somar todos os canais de Fourier com a mesma convenção de modos assinados;
3. preservar os termos de fronteira temporais e espaciais;
4. combinar A, B e os demais blocos da ação na mesma normalização;
5. só então calcular as derivadas de Euler–Lagrange e comparar Hessianos, restrições e possíveis redefinições locais invertíveis.

A não nulidade de \(C_{11}\) não exclui cancelamento com outros termos, nem prova inequivalência de ações. Analogamente, a proporcionalidade de \(\Delta\dot B\) às EOM não prova equivalência por redefinição de campos.

## 5. Classificação

- **Demonstrado no escopo herdado:** as formas reduzidas de B em 90° e 45°; a seleção dos slots de EOM pela projeção TT; os coeficientes estáticos \(C_{11}\) não nulos e sua razão 1/2.
- **Verificado nesta etapa:** consistência algébrica das expressões reduzidas e separação dos papéis formais dos blocos A e B.
- **Não demonstrado:** reconstrução do funcional residual total; cancelamento entre A, B e demais contribuições; equivalência ou inequivalência das ações.
- **Em aberto:** construir o funcional completo em uma normalização comum e executar sua comparação variacional off-shell.

## 6. Reprodução

Comando: python verificadores/compatibilidade-blocos-A-B-etapa229.py

O workflow correspondente executa cinco testes simbólicos com SymPy. Trata-se de auditoria de consistência/regressão das identidades já estabelecidas, não de uma derivação independente de todos os kernels de origem.
