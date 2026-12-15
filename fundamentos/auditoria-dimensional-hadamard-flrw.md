# Auditoria dimensional do setor Hadamard em FLRW — Etapa 181

**Data:** 15/12/2026  
**Escopo:** códigos do escalar livre massivo minimamente acoplado, estados Hadamard excitados e diferenças do tensor energia-momento.  
**Estado:** auditoria de unidades e nondimensionalização; não é identificação física do setor nano-oscilante.

## 1. Resultado principal

Os scripts usam a convenção numérica (c=\hbar=m=1), explicitada no fundamento da integral renormalizada. Assim, os valores numéricos de (k), (eta), (a) e das integrais não são grandezas SI independentes: são representações em unidades da massa de referência (m).

A leitura coerente do sistema de modos é:

| Grandeza | Dimensão em unidades (c=\hbar=1) | Variável numérica do código |
|---|---:|---|
| Massa de referência (m) | massa | (m=1) |
| Número de onda comóvel (k) | massa | (ar k=k/m) |
| Tempo conforme (eta) | massa(^{-1}) | (ar\eta=m\eta) |
| Fator de escala (a) | adimensional | (a(\bar\eta)) |
| Frequência conforme (omega) | massa | (ar\omega=\omega/m) |
| Modo canônico (v_k), na normalização de Fourier usada | massa(^{-1/2}) | (v_k=m^{-1/2}\bar v_{\bar k}) |
| Densidade e pressão | massa(^{4}) | (\rho=m^4\bar\rho), (p=m^4\bar p) |

As barras indicam variáveis numéricas adimensionais, não novos observáveis.

## 2. Equação de modos e escala de referência

A equação dimensional do campo de teste é

[
\frac{d^2v_k}{d\eta^2}
+\left(k^2+m^2a^2-\frac{a''}{a}\right)v_k=0.
]

Definindo

[
\bar\eta=m\eta,\qquad \bar k=\frac{k}{m},
\qquad \bar v_{\bar k}=\sqrt m\,v_k,
]

a equação assume a forma numérica

[
\frac{d^2\bar v_{\bar k}}{d\bar\eta^2}
+\left(\bar k^2+a^2-
\frac{a_{,\bar\eta\bar\eta}}{a}\right)\bar v_{\bar k}=0.
]

Portanto, no código com (m=1), os números atribuídos a (k) e (eta) devem ser lidos como (ar k) e (ar\eta). O perfil (a=\eta^2) é uma função da coordenada conforme adimensional (ar\eta). Escrito em coordenada dimensional, seria (a=(m\eta)^2), se essa for a parametrização de fundo escolhida.

A normalização Wronskiana permanece consistente:

[
v_k\frac{dv_k^*}{d\eta}
-v_k^*\frac{dv_k}{d\eta}=i,
]

pois (v_k=m^{-1/2}\bar v) e (d/d\eta=m,d/d\bar\eta).

## 3. Densidade espectral

Nos códigos de diferenças de estados aparece o fator

[
\frac{k^2}{4\pi^2a^4}
\left(|v_k'-\mathcal Hv_k|^2+
(k^2+m^2a^2)|v_k|^2\right),
]

integrado em (dk). Com as dimensões da tabela, o integrando tem dimensão massa(^{3}) e a integração em (dk) produz massa(^{4}). Isso justifica a unidade declarada (m^4) para a densidade e pressão numéricas.

A expressão assintótica (b^2k_c^4/(16\pi^2a^4)) também tem dimensão massa(^{4}), desde que (k_c) seja dimensional. No cálculo numérico atual, o parâmetro fornecido é (ar k_c=k_c/m).

## 4. Conversão SI — somente condicional

Se e somente se for escolhida uma massa física de referência (m_{\rm ref}), então:

[
k_{\rm SI}=\bar k\frac{m_{\rm ref}c}{\hbar},
\qquad
\eta_{\rm SI}=\bar\eta\frac{\hbar}{m_{\rm ref}c},
]

[
\lambda_{\rm phys}
=\frac{2\pi a}{k_{\rm SI}}
=\frac{2\pi a\hbar}{\bar k\,m_{\rm ref}c},
\qquad
\rho_{\rm SI}
=\bar\rho\frac{m_{\rm ref}^4c^5}{\hbar^3}.
]

Para a escala do filtro, substituir (ar k) por (ar k_c). A conversão não escolhe (m_{\rm ref}), não escolhe o instante (a), e não demonstra que o filtro represente uma estrutura física de comprimento nanométrico.

## 5. Distinções entre modelos no repositório

- O setor Hadamard desta auditoria é um **campo escalar livre de teste**, com massa (m=1), fundo FLRW prescrito e diferença de estados.
- O estudo de perturbações cosmológicas com variável (Q) usa uma ação quadrática reduzida e declara (M_{\rm Pl}=m=1). Não se deve identificar automaticamente seu (Q), sua massa efetiva ou seu tensor com o escalar livre usado na renormalização Hadamard.
- Nenhum dos dois modelos constitui ainda uma ação microscópica para o espaço nano-oscilante.

## 6. Classificação epistemológica

**Demonstrado por auditoria do código e das convenções declaradas:** os resultados de densidade/pressão são números em unidades naturais (m^4), e os parâmetros espectrais são números em unidades da massa de referência.

**Demonstrado dimensionalmente, sob essa convenção:** (k=m\bar k), (eta=\bar\eta/m), (ho=m^4\bar\rho), e (lambda_{\rm phys}=2\pi a/(m\bar k)) em unidades naturais.

**Em aberto:** valor físico de (m_{\rm ref}); origem dinâmica do filtro gaussiano; identificação do campo de teste com algum grau de liberdade do modelo nano-oscilante; escala física e época em que a comparação nanométrica deveria ocorrer.

**Não demonstrado:** que qualquer valor numérico atual de (k_c) corresponda a (10^{-9}\,\mathrm m), que o tensor calculado seja o do setor nano-oscilante, ou que haja compatibilidade com limites energéticos, locais e cosmológicos.

## 7. Decisão e próximo passo

A conversão dimensional está formalizada, mas permanece condicional à escolha independente de (m_{\rm ref}). Não ajustar (m) para obter um nanômetro. Antes de qualquer retroação, é necessário derivar uma ação para o setor nano-oscilante, identificar seus graus de liberdade e obter uma escala física sem ajuste ad hoc.

## Referências internas

- [Quantização canônica e teste adiabático dos modos escalares](quantizacao-canonica-modos-escalar-flrw.md).
- [Integral renormalizada de um escalar massivo em FLRW](integral-renormalizada-escalar-massivo-flrw.md).
- [Normalização do fator de escala e significado físico de (k_c)](normalizacao-fator-escala-kc-si.md).
- [Dependência da média de fase Hadamard na escala característica](escala-caracteristica-media-fase-hadamard-flrw.md).
