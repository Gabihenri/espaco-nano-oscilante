# Calibração condicional do corte espectral para uma escala nanométrica

**Etapa:** 182  
**Estado:** conversão dimensional condicional; nenhuma identificação física de massa foi adotada.

## 1. Objetivo

Tornar explícita a diferença entre três quantidades que podem ser chamadas informalmente de “escala de 1 nm”:

1. o comprimento inverso (1/k_c);
2. o comprimento de onda (2\pi/k_c);
3. o comprimento de Compton reduzido (\hbar/(mc)) da massa usada como unidade de referência.

Elas não são intercambiáveis.

## 2. Relação dimensional auditada

Na convenção (c=\hbar=1), o código usa números adimensionais (\\bar{k}_c=k_c/m_{ref}). Restaurando SI e adotando (a_0=1),

\[
k_{c,SI}=\bar k_c\frac{m_{ref}c}{\hbar},
\qquad
\lambda_{c,phys}(t)=\frac{2\pi a(t)}{k_{c,SI}}
=\frac{2\pi a(t)\hbar}{\bar k_c m_{ref}c}.
\]

Defina o comprimento de Compton reduzido da massa de referência:

\[
\ell_{C,ref}=\frac{\hbar}{m_{ref}c}.
\]

Então

\[
\boxed{\lambda_{c,phys}(t)=\frac{2\pi a(t)}{\bar k_c}\ell_{C,ref}}.
\]

A escala inversa associada ao corte é, por sua vez,

\[
\boxed{\frac{a(t)}{k_{c,SI}}=\frac{a(t)}{\bar k_c}\ell_{C,ref}}.
\]

## 3. Duas calibrações condicionais para 1 nm

Usando (\hbar c=197.326980459\,\mathrm{eV\,nm}):

### Convenção A — (1/k_c=1\,\mathrm{nm}) hoje

Com (a_0=1),

\[
m_{ref}c^2=\frac{197.326980459}{\bar k_c}\,\mathrm{eV}.
\]

Para (\\bar{k}_c=1), isso corresponderia a (m_{ref}c^2\approx197.327\,\mathrm{eV}). O comprimento de onda convencional seria (2\pi\,\mathrm{nm}), não 1 nm.

### Convenção B — (2\pi/k_c=1\,\mathrm{nm}) hoje

Com (a_0=1),

\[
m_{ref}c^2=\frac{1239.841984}{\bar k_c}\,\mathrm{eV}.
\]

Para (\\bar{k}_c=1), isso corresponderia a (m_{ref}c^2\approx1.23984\,\mathrm{keV}).

Os valores acima são apenas consequências dimensionais das duas convenções. **Não selecionam uma massa física**, não identificam uma partícula e não calibram o modelo.

## 4. Por que isso não resolve a hipótese nano-oscilante

O filtro gaussiano (f_k=\exp[-(k/k_c)^2]) é uma ponderação espectral, não um modo monocromático. Mesmo após escolher uma unidade de massa, ainda seria necessário derivar (k_c) de uma ação ou mecanismo físico do setor proposto.

A identificação arbitrária de (m_{ref}) para fazer (1/k_c) ou (2\pi/k_c) coincidir com 1 nm seria ajuste por construção e não evidência.

Além disso, os cálculos Hadamard auditados pertencem a um escalar livre de teste em fundo FLRW prescrito. Não se pode identificar automaticamente esse campo de referência com os graus de liberdade da hipótese de espaço nano-oscilante.

## 5. Decisão metodológica

- Manter (\\bar{k}_c) como parâmetro adimensional nos resultados atuais.
- Não reportar comprimento em SI até que (m_{ref}), a normalização de (a) e a origem dinâmica do filtro sejam fixados independentemente.
- Se uma escala de 1 nm for postulada em etapa futura, declarar explicitamente se ela significa (1/k_c), (2\pi/k_c) ou outra escala física.
- Comparar a massa necessária com restrições e observáveis somente depois de derivar o mecanismo físico, sem escolher a massa para obter o resultado desejado.

## 6. Classificação epistemológica

**Demonstrado:** as relações dimensionais acima e a diferença de fator (2\pi) entre comprimento inverso e comprimento de onda.

**Condicional:** os valores de energia de referência (197,327 eV ou 1,23984 keV para (\\bar{k}_c=1)) dependem da definição escolhida para “1 nm”.

**Em aberto:** massa física de referência, mecanismo gerador do corte, amplitude e acoplamento geométrico.

**Não demonstrado:** existência de uma oscilação métrica nanométrica, compatibilidade experimental/cosmológica ou backreaction.

## Referência de constantes

CODATA: (\hbar c\approx197.326980459\,\mathrm{eV\,nm}). O uso dessa constante serve apenas para conversão dimensional.
