# Separação dos espaços de coeficientes: resíduo estático A e setor derivativo B — Etapa 243

## 1. Pergunta

Depois de colocar os blocos numa convenção modal comum (Etapa 242), podemos combinar diretamente o resíduo estático \(\Delta_A\) com a diferença off-shell/on-shell de \(\dot B\) e decidir se o resíduo total desaparece?

A resposta metodológica é negativa sem reconstruir o funcional completo. Esta etapa torna explícita a razão algébrica: os objetos vivem em espaços de jatos diferentes antes de qualquer redução pelas EOM dos modos.

## 2. Base de jatos independentes

Para cada modo escalar, introduza os dados independentes
\[
(Q_k,\dot Q_k,\ddot Q_k).
\]
A EOM linear é
\[
\mathcal E_k=\ddot Q_k+3H\dot Q_k+\Omega_k^2Q_k,
\qquad \Omega_k^2=k^2/a^2+M_Q^2.
\]

O resíduo estático da Etapa 226, após restrições lineares e equações de fundo, é bilinear apenas em \(Q_p,\dot Q_p,Q_q,\dot Q_q\):
\[
\Delta_A=C_{00}Q_pQ_q+C_{01}Q_p\dot Q_q
+C_{10}\dot Q_pQ_q+C_{11}\dot Q_p\dot Q_q.
\]
Em particular, os coeficientes de qualquer monômio com \(\ddot Q_p\) ou \(\ddot Q_q\) são zero.

Já a diferença herdada do bloco derivativo é:
\[
\Delta_{\rm off-on}\dot B_{90}
=-F(\mathcal E_pQ_q-\mathcal E_qQ_p),
\]
\[
\Delta_{\rm off-on}\dot B_{45}
=-F\mathcal E_pQ_q,
\qquad
F=\frac{a^3\kappa\dot{\bar\phi}^{\,2}}{8H^2}.
\]
Ao expandir as EOM nos jatos independentes, surgem os coeficientes de aceleração:
- 90°: \(-F\) para \(\ddot Q_pQ_q\) e \(+F\) para \(Q_p\ddot Q_q\);
- 45°: \(-F\) para \(\ddot Q_pQ_q\), sem o canal \(Q_p\ddot Q_q\).

Para \(F\ne0\), esses coeficientes são não nulos. Logo, \(\Delta_A\) e \(\Delta_{\rm off-on}\dot B\) não são polinômios no mesmo subespaço de jatos: a primeira é de ordem temporal no máximo um em cada fator, enquanto a segunda contém acelerações independentes.

## 3. Consequência para a comparação

A observação acima não prova que o resíduo completo seja não nulo. Outros termos do funcional variacional, a regra da cadeia funcional, integrações por partes e termos de fronteira podem reorganizar ou cancelar os coeficientes de aceleração. O que ela prova é mais restrito e útil:

1. não se pode somar os coeficientes \(C_{mn}\) da Etapa 226 diretamente às fórmulas EOM-proporcionais da Etapa 229;
2. a redução on-shell \(\mathcal E_k=0\) remove os termos de aceleração, mas não estabelece uma identidade off-shell;
3. qualquer alegação de cancelamento exige primeiro reconstruir \(A+B\dot h\), variar o funcional reduzido com a regra da cadeia completa e comparar os coeficientes no mesmo espaço de jatos;
4. as fronteiras \([B\delta h]\) e \([fB]\) continuam distintas.

## 4. Verificação simbólica

O verificador SymPy:
- reconstrói as duas expressões EOM-proporcionais;
- expande \(\mathcal E_k\) em \(\ddot Q_k,\dot Q_k,Q_k\);
- extrai os coeficientes dos monômios de aceleração em 90° e 45°;
- confirma que \(\Delta_A\) não contém acelerações e que os canais de aceleração de 90° e 45° diferem;
- verifica \(C_{11}^{45}=C_{11}^{90}/2\), sem combinar esse coeficiente com \(\Delta\dot B\).

## 5. Classificação

**Demonstrado nesta etapa:** separação algébrica dos espaços de jatos de \(\Delta_A\) e \(\Delta_{\rm off-on}\dot B\), bem como a seleção dos canais de aceleração nas duas geometrias.

**Herdado:** expressões de \(\Delta_A\) da Etapa 226 e de \(\Delta_{\rm off-on}\dot B\) da Etapa 229.

**Não demonstrado:** nulidade ou não nulidade do resíduo funcional total; equivalência off-shell/on-shell das ações; cancelamento por integração por partes ou redefinição de campos.

**Em aberto:** reconstruir o funcional modal reduzido completo, incluindo todos os canais ordenados e conjugados, derivadas temporais, restrições e fronteiras, e só então calcular seus coeficientes de Euler–Lagrange.

## 6. Reprodução

\`python verificadores/separacao-jatos-A-B-etapa243.py\`
