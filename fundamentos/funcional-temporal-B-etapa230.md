# Reconstrução variacional do funcional temporal B — Etapa 230

## 1. Objetivo e distinção essencial

As Etapas 219 e 224–229 identificaram o coeficiente temporal B, sua derivada e a diferença off-shell/on-shell de \(\dot B\). Esta etapa retorna ao funcional que gera esse termo, mantendo separados:

1. a ação cúbica que contém \(B\dot h\);
2. a contribuição \(-\dot B\) à equação de Euler–Lagrange para a amplitude tensorial \(h\);
3. a normalização \(f=8\kappa/a^3\) usada para comparar fontes ADM e variacionais.

Esses três objetos não devem ser confundidos.

## 2. Reconstrução do canal de Fourier

Na convenção de polarização adotada, para cada tripla ordenada \(\mathbf g+\mathbf r+\mathbf s=0\):
\[
B_{\mathbf g\mathbf r\mathbf s}(t)
=-\frac{a^3}{\kappa}\alpha_{\mathbf r}(t)
\operatorname{tr}(T_{\mathbf g}S_{\mathbf s}),
\qquad
T_{\mathbf g}=\frac{e}{4},
\qquad
S_{\mathbf s}=\frac{\mathbf s\mathbf s}{a^2}\chi_{\mathbf s}.
\]
O coeficiente inclui os fatores de fundo, lapse, shift, polarização e momento. A contribuição correspondente ao modo tensorial de amplitude \(h_{\mathbf g}\) é
\[
S_{B,\mathbf g\mathbf r\mathbf s}^{(3)}
=\int dt\,B_{\mathbf g\mathbf r\mathbf s}(t)\dot h_{\mathbf g}(t),
\]
com a soma sobre as triplas e os modos assinados da convolução original. A expressão deve ser entendida com a mesma convenção de volume/normalização de Fourier usada na reconstrução da Etapa 215; nenhum fator de simetria novo é introduzido aqui.

## 3. Variação funcional e fronteira da ação

Para um canal, mantendo \(B\) independente de \(h\) na variação tensorial considerada:
\[
\delta S_B^{(3)}
=\int_{t_i}^{t_f} B\,\delta\dot h\,dt
=\left[B\,\delta h\right]_{t_i}^{t_f}
-\int_{t_i}^{t_f}\dot B\,\delta h\,dt.
\]
Logo,
\[
\boxed{\frac{\delta S_B^{(3)}}{\delta h}=-\dot B.}
\]
Com \(\delta h(t_i)=\delta h(t_f)=0\), o termo de fronteira da primeira variação desaparece e a contribuição bulk à EOM é exatamente \(-\dot B\). Isso não autoriza remover \(B\dot h\) do funcional sem acompanhar a transformação da ação:
\[
B\dot h=\frac{d}{dt}(Bh)-\dot B h.
\]
As duas densidades diferem por uma derivada total e geram a mesma EOM sob condições de fronteira compatíveis, mas os funcionais de ação diferem pelo termo \([Bh]_{t_i}^{t_f}\).

## 4. Normalização da fonte: uma segunda identidade de fronteira

Na comparação ADM–ação das Etapas 217 e 222, a fonte contém
\[
f(t)(A-\dot B),\qquad f(t)=\frac{8\kappa}{a^3},
\qquad \dot f=-3Hf.
\]
A integração por partes da parcela de diagnóstico \(f\dot B\) dá
\[
\boxed{
\int_{t_i}^{t_f}f\dot B\,dt
=[fB]_{t_i}^{t_f}+3\int_{t_i}^{t_f}HfB\,dt.
}
\]
Equivalentemente,
\[
-\int f\dot B\,dt
=-[fB]_{t_i}^{t_f}-3\int HfB\,dt.
\]
A fronteira \([fB]\) pertence à integração da fonte normalizada; não é a mesma expressão que a fronteira \([B\delta h]\) da primeira variação da ação. O verificador mantém ambas separadas.

## 5. Relação com a auditoria off-shell

A Etapa 224 encontrou \(\Delta_{\rm off-on}\dot B\) proporcional às EOM escalares dos modos no slot do shift. A identidade variacional desta etapa mostra onde essa derivada entra: como contribuição \(-\dot B\) à EOM tensorial. Contudo, não se pode concluir que a diferença entre as fontes completas seja removida apenas por essa identidade. Ainda é necessário variar o funcional completo, somar todos os canais e combinar os blocos A, B e os termos restantes na mesma normalização.

Também não se integra \(\Delta\dot B\) isoladamente para declarar uma diferença entre ações: a constante de integração e as condições de fronteira precisam ser fixadas a partir do funcional original.

## 6. Verificações e classificação

O verificador SymPy testa cinco identidades:
- Euler–Lagrange de \(B\dot h\);
- decomposição da primeira variação em fronteira e bulk;
- integração por partes de \(f\dot B\) para \(f\) geral;
- redução ao peso cosmológico \(\dot f=-3Hf\);
- distinção algébrica entre as duas fronteiras.

**Demonstrado nesta etapa:** a contribuição \(-\dot B\) à EOM tensorial, a fronteira \([B\delta h]\) e a identidade ponderada \([fB]+3\int HfB\).

**Herdado, não rederivado aqui:** a forma explícita de \(B_{\mathbf g\mathbf r\mathbf s}\) e sua diferença off-shell/on-shell nas tríades de controle das Etapas 215 e 224.

**Não demonstrado:** que o resíduo ADM–ação completo seja apenas uma fronteira, uma combinação das EOM ou que as ações completas sejam equivalentes.

## 7. Reprodução

Comando: python verificadores/funcional-temporal-B-etapa230.py

A CI executa cinco testes simbólicos. Os testes verificam identidades variacionais gerais; não substituem a auditoria dos kernels completos nem fixam condições físicas de contorno.
