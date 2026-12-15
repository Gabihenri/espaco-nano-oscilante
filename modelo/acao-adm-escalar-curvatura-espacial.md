# Ação ADM escalar: contribuição da curvatura espacial

**Etapa 31 — derivação independente do termo \({}^{(3)}R\) na ação gravitacional.**

## 1. Convenções

Usamos assinatura \((-+++ )\), ação gravitacional
\[
S_g=\frac{M_{\rm Pl}^2}{2}\int d^4x\sqrt{-g}(R-2\Lambda),
\]
e a decomposição ADM
\[
ds^2=-N^2dt^2+h_{ij}(dx^i+N^idt)(dx^j+N^jdt).
\]
No gauge escalar:
\[
N=1+\alpha,\qquad N_i=\partial_i\beta,
\qquad h_{ij}=a^2e^{2\zeta}\delta_{ij}.
\]
A parte espacial da ação ADM é
\[
S_{R^{(3)}}=\frac{M_{\rm Pl}^2}{2}
\int dt\,d^3x\,N\sqrt h\,{}^{(3)}R.
\]

## 2. Curvatura tridimensional

Para uma métrica conformemente plana \(h_{ij}=a^2e^{2\zeta}\delta_{ij}\), em três dimensões:
\[
{}^{(3)}R=a^{-2}e^{-2\zeta}
[-4\partial^2\zeta-2(\partial_i\zeta)^2].
\]
Como \(\sqrt h=a^3e^{3\zeta}\), segue exatamente
\[
N\sqrt h\,{}^{(3)}R
=a(1+\alpha)e^{\zeta}
[-4\partial^2\zeta-2(\partial_i\zeta)^2].
\]

## 3. Expansão até segunda ordem

Descartando divergências totais espaciais e termos de ordem cúbica:
\[
\int d^3x\,N\sqrt h\,{}^{(3)}R
=\int d^3x\,a[
2(\partial_i\zeta)^2+
4\partial_i\alpha\partial_i\zeta]+O(3).
\]
Logo,
\[
\boxed{
S_{R^{(3)}}^{(2)}
=M_{\rm Pl}^2\int dt\,d^3x\,a
[(\partial_i\zeta)^2+
2\partial_i\alpha\partial_i\zeta].
}
\]

O primeiro termo é o gradiente da curvatura escalar espacial; o segundo acopla o lapse à curvatura. Não há termo \(\alpha^2\) proveniente de \({}^{(3)}R\) nesta parametrização, pois o lapse entra linearmente no fator \(N\sqrt h\).

## 4. Controles

- Para \(\alpha=0\), o termo é \(+M_{\rm Pl}^2a(\partial\zeta)^2\).
- Para \(\zeta=0\), a contribuição é nula.
- O termo misto pode ser escrito, por integração por partes, como \(-2M_{\rm Pl}^2a\alpha\partial^2\zeta\).
- O resultado depende da convenção \(h_{ij}=a^2e^{2\zeta}\delta_{ij}\); não deve ser misturado sem conversão com convenções que usam \(e^{-2\psi}\).

## 5. Limite desta etapa

Este arquivo deriva somente a contribuição de curvatura intrínseca espacial. Ainda faltam os termos \(K_{ij}K^{ij}-K^2\), o termo cosmológico, a combinação com a ação material e as equações de restrição do lapse e shift. Portanto, nenhum sinal cinético físico de \(\zeta\) foi concluído nesta etapa.

## 6. Próximo passo

Expandir o termo de curvatura extrínseca na mesma parametrização, mantendo todos os termos quadráticos em \(\alpha,\beta,\zeta\), e só então somá-lo às contribuições espacial e material.
