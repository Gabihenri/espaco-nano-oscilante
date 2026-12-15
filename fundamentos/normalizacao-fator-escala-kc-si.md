# Normalização do fator de escala e significado físico de $k_c$

**Etapa:** 180  
**Estado:** derivação cinemática e dimensional; identificação física do corte ainda em aberto.

## 1. Pergunta e resposta curta

O parâmetro $k_c$ usado no filtro

\[
f_k=\exp[-(k/k_c)^2]
\]

é, no estudo atual, uma escala espectral comóvel do modelo numérico. Os arquivos existentes não fixam uma normalização física do fator de escala, uma unidade dimensional para a coordenada espacial, nem uma massa física para a escolha computacional $m=1$. Portanto, **não é legítimo converter os valores numéricos de $k_c$ diretamente em nanômetros ou metros**.

## 2. Geometria e liberdade de normalização

Para FLRW espacialmente plano, em tempo conforme,

\[
ds^2=a(\eta)^2\left[-d\eta^2+d\mathbf{x}^2\right],
\qquad d\eta=dt/a(t)
\]

quando $c=1$. A distância própria, em uma hipersuperfície de tempo cósmico fixo, entre pontos com separação comóvel $\Delta x$ é

\[
\ell_{\rm phys}(t)=a(t)\,|\Delta\mathbf{x}|.
\]

Se $\mathbf{x}$ tem unidade de comprimento, $a$ é adimensional. A transformação constante

\[
\mathbf{x}'=\mathbf{x}/C,\qquad a'=Ca,\qquad k'=Ck
\]

não altera a métrica nem a quantidade física $a/k$. A normalização $a(t_0)=1$ fixa essa liberdade convencional para um universo espacialmente plano, desde que as coordenadas comóveis sejam expressas na unidade de comprimento escolhida.

## 3. Número de onda e comprimento físico

Com a convenção $a(t_0)=1$ e coordenadas comóveis dimensionais:

\[
k_{\rm phys}(t)=\frac{k}{a(t)},\qquad
\lambda_{\rm phys}(t)=\frac{2\pi a(t)}{k}.
\]

Para o parâmetro de corte:

\[
\lambda_{c,\rm phys}(t)=\frac{2\pi a(t)}{k_c}.
\]

A escala $1/k_c$ é o comprimento inverso associado ao corte; $2\pi/k_c$ é o comprimento de onda convencional. Não se deve confundir esses dois números. Tampouco se deve supor que o corte gaussiano seja um modo monocromático: $k_c$ caracteriza a largura do filtro, não uma onda única.

## 4. Convenção alternativa

Também é possível usar coordenadas espaciais adimensionais e atribuir dimensão de comprimento ao fator de escala. Nesse pacote, $k$ é adimensional e a relação física continua sendo $\lambda_{\rm phys}=2\pi a/k$. As duas convenções são equivalentes, mas suas unidades não podem ser misturadas. Este projeto adotará, para futuras conversões observacionais, a convenção explícita $a_0=1$, $\mathbf{x}$ em metros (ou Mpc) e $k$ em unidade inversa correspondente. Isso é uma escolha de trabalho futura, não uma propriedade já implementada no cálculo Hadamard.

## 5. O que os cálculos atuais permitem afirmar

O protocolo Hadamard existente usa campo massivo com $m=1$, fundo prescrito $a(\eta)=\eta^2$ para $\eta\geq1$, e valores numéricos de $k_c$. Os resultados são reportados em unidades naturais $m^4$. Isso define escalas relativas ao sistema de unidades interno, mas não informa o valor de $m$ em eV, joules ou kg, nem a conversão das coordenadas comóveis para metros.

Se $m$ for usado como escala de referência, uma formulação adimensional deve declarar explicitamente, por exemplo,

\[
\widehat{k}=k/m,\qquad \widehat{k}_c=k_c/m,
\qquad \ell_m=\hbar/(mc).
\]

Só após identificar a massa física $m_{\rm SI}$ e a convenção dimensional de $a,\eta,\mathbf{x}$ será possível converter $\widehat{k}_c$ em comprimento físico. O código atual não fornece essa identificação.

## 6. Separação entre escala cosmológica e hipótese nanométrica

A expressão

\[
\lambda_{c,\rm phys}(t_0)=2\pi/k_c
\]

só pode ser usada numericamente depois que $k_c$ estiver em $\mathrm{m}^{-1}$ na convenção $a_0=1$. Para testar uma escala nominal $\ell_{\rm nano}=10^{-9}\,\mathrm m$, há duas definições distintas que não devem ser confundidas:

- identificar $1/k_c=10^{-9}\,\mathrm m$; ou
- identificar $2\pi/k_c=10^{-9}\,\mathrm m$.

A escolha deve vir da definição física do mecanismo que produz o filtro, não de ajuste posterior. A etapa presente não escolhe nenhuma das duas.

## 7. Resultado e classificação

- **Demonstrado (cinemática):** $a/k$ é invariante sob a reescala constante coordenada descrita acima; $k_{\rm phys}=k/a$ e $\lambda_{\rm phys}=2\pi a/k$ no pacote dimensional adotado.
- **Demonstrado (auditoria do código/documentação):** os resultados atuais não fixam $m$ em unidades SI nem uma normalização dimensional que permita converter $k_c$ em metros.
- **Conjectura:** nenhuma nova conjectura física é necessária nesta etapa.
- **Em aberto:** identificação do mecanismo que gera $k_c$, massa física de referência, amplitude, normalização operacional e correspondência com a escala nanométrica.
- **Não demonstrado:** compatibilidade com limites energéticos, experimentos locais, dados cosmológicos ou backreaction.

## 8. Próxima tarefa

Antes de qualquer estimativa de energia em SI, auditar o verificador e a equação de modos para identificar exatamente como $m=1$, $k$, $\eta$ e $a$ foram nondimensionalizados. Em seguida, definir um parâmetro físico de referência independente e propagar sua unidade por todas as grandezas. Só depois comparar com limites experimentais e observacionais.

## Referências

1. Astropy Collaboration, documentação de cosmologia FLRW, parâmetro `scale_factor0` e convenção comum $a_0=1$: https://docs.astropy.org/en/stable/api/astropy.cosmology.FLRW.html
2. Planck Collaboration, *Planck 2018 results. VI. Cosmological parameters*, A&A 641, A6 (2020), DOI: https://doi.org/10.1051/0004-6361/201833910. As tabelas definem escalas comóveis, incluindo números de onda em $\mathrm{Mpc}^{-1}$.
3. Hogg, D. W., *Distance measures in cosmology*, arXiv:astro-ph/9905116: https://arxiv.org/abs/astro-ph/9905116. Referência de convenções de distância cosmológica.
4. Baumann, D., *Cosmology* (lecture notes), seção sobre coordenadas comóveis e fator de escala: https://arxiv.org/abs/1807.03098.

A revisão é uma auditoria de convenções e dimensionalidade; não é uma alegação de originalidade.