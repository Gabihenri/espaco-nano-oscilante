# Perturbação conforme espaço-temporal: equações e restrição hamiltoniana

**Data:** 15/12/2026  
**Natureza:** estudo de fundamentos; extensão dinâmica do ansatz conforme, sem numeração no pipeline da Etapa 178.  
**Convenções:** assinatura \((-+++ )\), \(c=1\), coordenadas \((t,x,y,z)\), \(\eta_{\mu\nu}=\mathrm{diag}(-1,1,1,1)\).

## 1. Ansatz dinâmico

Consideramos
\[
g_{\mu\nu}=e^{2\phi(t,x)}\eta_{\mu\nu},
\qquad
\phi(t,x)=\varepsilon\cos(\omega t)\cos(kx).
\]
Agora há dependência temporal e espacial. O fator conforme é positivo para todo \(\phi\), portanto a métrica permanece não degenerada. O ansatz é periódico e útil como teste matemático, mas ainda não foi deduzido de um mecanismo microscópico.

Definimos derivadas em relação às coordenadas e
\[
\Box_\eta\phi=-\partial_t^2\phi+\partial_x^2\phi,
\qquad
(\partial\phi)^2_\eta=-(\partial_t\phi)^2+(\partial_x\phi)^2.
\]

## 2. Tensor de Einstein em forma fechada

Para uma transformação conforme em quatro dimensões, o tensor de Einstein pode ser escrito diretamente em termos de \(\phi\):
\[
G_{\mu\nu}
=-2\partial_\mu\partial_\nu\phi
+2\partial_\mu\phi\,\partial_\nu\phi
+\eta_{\mu\nu}\left[
2\Box_\eta\phi+(\partial\phi)^2_\eta
\right].
\]
Esta expressão é exata; não foi feita expansão em \(\varepsilon\).

Em particular,
\[
G_{00}=3\phi_t^2-2\phi_{xx}-\phi_x^2.
\]
Os termos temporais e espaciais entram de maneira diferente. Não é correto transportar para este caso a média nula encontrada no ansatz puramente espacial.

## 3. Restrição hamiltoniana e densidade medida

Na foliação \(t=\mathrm{const}\), temos lapse \(N=e^\phi\), shift nulo e
\[
\gamma_{ij}=e^{2\phi}\delta_{ij},\qquad
n^\mu=e^{-\phi}\delta^\mu_0.
\]
Adotando a convenção ADM
\[
K_{ij}=-\frac{1}{2N}\partial_t\gamma_{ij}
=-e^{-\phi}\phi_t\gamma_{ij},
\]
seguem
\[
K=-3e^{-\phi}\phi_t,\qquad
K_{ij}K^{ij}=3e^{-2\phi}\phi_t^2.
\]
A curvatura escalar intrínseca das fatias é
\[
{}^{(3)}R=e^{-2\phi}
\left[-4\phi_{xx}-2\phi_x^2\right].
\]
A restrição hamiltoniana,
\[
{}^{(3)}R+K^2-K_{ij}K^{ij}=16\pi G_N\rho,
\]
dá
\[
8\pi G_N\rho
=e^{-2\phi}
\left(3\phi_t^2-2\phi_{xx}-\phi_x^2\right)
=G_{\mu\nu}n^\mu n^\nu.
\]
Isso confere com a projeção normal do tensor de Einstein calculado covariantemente.

Para o perfil escolhido,
\[
\boxed{
8\pi G_N\rho
=e^{-2\varepsilon\cos(\omega t)\cos(kx)}
\left[
3\varepsilon^2\omega^2\sin^2(\omega t)\cos^2(kx)
+2\varepsilon k^2\cos(\omega t)\cos(kx)
-\varepsilon^2k^2\cos^2(\omega t)\sin^2(kx)
\right].
}
\]
A densidade local inferida muda de sinal em partes do espaço-tempo para amplitudes pequenas, devido ao termo linear em \(\varepsilon\). Portanto, o ansatz não assegura sequer uma densidade não negativa em todo ponto. Isso é um alerta físico, não uma prova geral de violação de uma condição de energia para toda interpretação possível.

## 4. Equações de campo e conservação

Se impusermos as equações de Einstein sem constante cosmológica,
\[
G_{\mu\nu}=8\pi G_N T_{\mu\nu},
\]
o tensor-fonte fica definido formalmente por \(T_{\mu\nu}=G_{\mu\nu}/(8\pi G_N)\). A identidade de Bianchi implica
\[
\nabla_\mu T^{\mu\nu}=0.
\]
Isso é conservação covariante necessária, mas não demonstra que a fonte corresponda a matéria, campo ou mecanismo microscópico conhecido. Para validar um modelo físico, ainda seria necessário especificar graus de liberdade, ação, equações próprias da matéria e condições de energia.

A restrição hamiltoniana é uma das quatro restrições de Einstein na decomposição 3+1. As três restrições de momento também devem ser verificadas para dados iniciais; as equações de evolução completam o sistema. A identidade de Bianchi não substitui essas equações nem fornece uma dinâmica microscópica.

## 5. O que está e não está estabelecido

- **Demonstrado algebricamente:** a forma fechada de \(G_{\mu\nu}\) para uma métrica conforme em Minkowski.
- **Verificado neste perfil:** a projeção normal \(G_{\mu\nu}n^\mu n^\nu\) coincide com a restrição hamiltoniana ADM.
- **Observação física:** a densidade formal não é garantidamente não negativa em todo ponto.
- **Não demonstrado:** fonte microscópica admissível, estabilidade, solução cosmológica, homogeneização ou compatibilidade observacional com FLRW.
- **Não inferível:** produção de energia escura ou aceleração cósmica pelo mecanismo proposto.

## 6. Próxima etapa técnica

O próximo teste deve calcular explicitamente as três restrições de momento e as componentes espaciais de evolução para o mesmo perfil, depois testar as condições de energia da fonte efetiva. Em seguida, deve-se comparar com um ansatz homogêneo FLRW, sem confundir uma média de escalares em uma foliação com um tensor cosmológico efetivo.

Este estudo é independente da integração DAG da Etapa 178 e não a valida nem destrava a Etapa 179.
