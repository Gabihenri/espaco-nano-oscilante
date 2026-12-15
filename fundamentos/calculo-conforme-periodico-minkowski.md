# Cálculo controlado — métrica conforme periódica em Minkowski

**Data:** 15/12/2026  
**Natureza:** estudo de fundamentos; não é etapa numerada do pipeline da Etapa 178.  
**Convenções:** assinatura \((-+++)\), coordenadas \((t,x,y,z)\).

## 1. Ansatz de teste

Adotamos a métrica conforme

\[
g_{\mu\nu}(x)=e^{2\phi(x)}\eta_{\mu\nu},
\qquad
\eta_{\mu\nu}=\operatorname{diag}(-1,1,1,1),
\]

com

\[
\phi(x)=\varepsilon\cos(kx),
\]

onde \(\varepsilon\) é adimensional e \(k\) tem dimensão de inverso de comprimento. O período espacial é \(L=2\pi/k\).

A escolha é deliberadamente simples: a perturbação é periódica no espaço, estática no tempo e conforme. Portanto, não representa uma onda gravitacional propagante nem uma solução de vácuo presumida.

## 2. Cálculo do tensor de Einstein

A partir da conexão de Levi-Civita da métrica completa, calculamos o tensor de Ricci e o tensor de Einstein sem truncar inicialmente em \(\varepsilon\). O resultado exato é diagonal:

\[
G_{\mu\nu}=
\begin{pmatrix}
\varepsilon k^2(2\cos kx-\varepsilon\sin^2kx)&0&0&0\\
0&3\varepsilon^2k^2\sin^2kx&0&0\\
0&0&\varepsilon k^2(\varepsilon\sin^2kx-2\cos kx)&0\\
0&0&0&\varepsilon k^2(\varepsilon\sin^2kx-2\cos kx)
\end{pmatrix}.
\]

Separando ordens:
- Ordem \(\varepsilon\): componentes 00, yy e zz proporcionais a \(\cos(kx)\); sua média uniforme em um período é zero.
- Ordem \(\varepsilon^2\): aparecem termos proporcionais a \(\sin^2(kx)\), cuja média uniforme é \(1/2\).

A média aritmética das componentes covariantes em coordenadas fixas, sobre um período, resulta em

\[
\overline{G}_{\mu\nu}^{\,\mathrm{coord}}=
\operatorname{diag}\left(
-\frac{\varepsilon^2k^2}{2},
\frac{3\varepsilon^2k^2}{2},
\frac{\varepsilon^2k^2}{2},
\frac{\varepsilon^2k^2}{2}
\right).
\]

Assim, neste ansatz, a média linear desaparece, mas a média coordenada dos termos quadráticos não desaparece.

## 3. Verificações simbólicas

O script [backreaction_conformal_minkowski.py](../verificadores/backreaction_conformal_minkowski.py) constrói a métrica, calcula os símbolos de Christoffel, o tensor de Ricci e o tensor de Einstein. Ele verifica simbolicamente:
1. as quatro componentes diagonais acima e o anulamento das componentes fora da diagonal;
2. a identidade de Bianchi contraída, \(\nabla_\mu G^{\mu\nu}=0\);
3. as médias coordenadas exatas em um período.

A identidade de Bianchi é uma verificação geométrica de consistência, não uma equação de movimento adicional.

## 4. Interpretação — e limite decisivo

O cálculo ilustra concretamente que uma perturbação com média espacial nula pode deixar termos quadráticos não nulos no tensor de Einstein.

Mas há três ressalvas essenciais:

1. **A média usada não é covariante.** É a média aritmética das componentes em coordenadas fixas. Componentes tensoriais em pontos diferentes não podem ser identificadas como um único tensor sem prescrever transporte, foliação e medida. Portanto, a média coordenada não deve ser chamada de tensor efetivo físico.
2. **O ansatz não é solução de vácuo.** Como \(G_{\mu\nu}\ne0\), a métrica exigiria uma fonte \(T_{\mu\nu}=G_{\mu\nu}/(8\pi G_N)\) se as equações de Einstein usuais fossem impostas. Não especificamos nem validamos essa fonte, suas condições de energia ou sua origem microscópica.
3. **Não há oscilação temporal.** O teste é espacial e estático. Não demonstra propagação, estabilidade dinâmica, compatibilidade com FLRW ou geração de energia escura.

A média das componentes também depende da parametrização e da escolha de coordenadas. O resultado serve como diagnóstico perturbativo, não como observável independente de gauge.

## 5. O que foi efetivamente aprendido

- **Demonstrado neste ansatz:** o termo linear tem média espacial nula, enquanto termos quadráticos deixam contribuições não nulas na média coordenada.
- **Verificado simbolicamente:** o tensor calculado satisfaz \(\nabla_\mu G^{\mu\nu}=0\).
- **Não demonstrado:** existência de uma fonte física admissível para essa métrica, interpretação covariante da média, solução dinâmica ou limite cosmológico.
- **Não inferível:** que o Espaço Nano-Oscilante produza energia escura ou uma constante cosmológica efetiva.

## 6. Próximo passo científico

O próximo teste deve evitar confundir uma média de componentes com uma média geométrica. Precisamos escolher explicitamente uma regra de média (por exemplo, média espacial em uma foliação especificada, com medida induzida e transporte definido quando necessário) e comparar:
- média das componentes de \(G_{\mu\nu}\);
- tensor construído a partir da métrica média, quando essa construção estiver bem definida;
- diferença entre ambos, mantendo a dependência de gauge visível.

Depois, será necessário substituir o ansatz estático por uma perturbação dependente do tempo e verificar as equações de campo e as restrições antes de qualquer interpretação cosmológica.

## 7. Relação com a Etapa 178

Este cálculo é independente do DAG de polarizações. A execução 49615904190 foi consultada em 15/12/2026 e terminou como cancelada; não houve aprovação integral. Este estudo não destrava a Etapa 179, não altera o motor físico canônico e não amplia o escopo de equivalência já testado.
