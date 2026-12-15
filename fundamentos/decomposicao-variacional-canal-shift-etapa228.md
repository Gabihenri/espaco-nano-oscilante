# Decomposição variacional do canal EOM associado ao shift — Etapa 228

## 1. Objetivo e limite

A Etapa 224 encontrou, na diferença off-shell/on-shell da derivada temporal do bloco B, um termo proporcional à EOM escalar no modo que ocupa o slot do shift:
\[
\Delta_{\rm off-on}\dot B
=-\sum_{\mathbf g+\mathbf r+\mathbf s=0}
\frac{a^3\alpha_{\mathbf r}\dot{\bar\phi}}
{8Hs^2}(e_{ij}s_is_j)\,\mathcal E_s.
\]
Nesta etapa isolamos um canal (r,s) e examinamos sua estrutura variacional, sem afirmar que ele seja o funcional residual completo da teoria.

Defina
\[
C_{rs}(t)=
-\frac{a^3\dot{\bar\phi}}{8Hs^2}
(e_{ij}s_is_j)\alpha_{\mathbf r}(t),
\qquad
\mathcal E_s=\ddot Q_s+3H\dot Q_s+\Omega_s^2 Q_s,
\]
onde \(\Omega_s^2=s^2/a^2+M_Q^2\). A convenção para \(\mathcal E_s\) segue a convenção adotada no verificador; o coeficiente completo é mantido em \(C_{rs}\).

## 2. Integração por partes exata

Para a densidade representativa \(L_{rs}=C_{rs}\mathcal E_s\), a identidade
\[
C_{rs}\ddot Q_s
=\frac{d}{dt}(C_{rs}\dot Q_s)
-\dot C_{rs}\dot Q_s
\]
dá
\[
\boxed{
C_{rs}\mathcal E_s
=(-\dot C_{rs}+3HC_{rs})\dot Q_s
+C_{rs}\Omega_s^2Q_s
+\frac{d}{dt}(C_{rs}\dot Q_s).
}
\]
Portanto, o termo EOM pode ser representado por um termo bulk de primeira ordem temporal mais uma fronteira explícita. Não é correto descartar a fronteira sem especificar as condições de variação nos extremos.

## 3. Derivadas variacionais

Tratando inicialmente \(\alpha_{\mathbf r}\) como variável independente, e escrevendo \(C_{rs}=G_{rs}\alpha_{\mathbf r}\), obtém-se
\[
\frac{\partial L_{rs}}{\partial\alpha_{\mathbf r}}
=G_{rs}\mathcal E_s.
\]
A derivada de Euler–Lagrange em relação a \(Q_s\), tanto na forma com aceleração quanto na forma bulk reduzida, é
\[
\boxed{
\frac{\delta L_{rs}}{\delta Q_s}
=C_{rs}\Omega_s^2
+\frac{d}{dt}(\dot C_{rs}-3HC_{rs}).
}
\]
O verificador confirma a igualdade das duas representações sem impor a EOM. Ao impor \(\mathcal E_s=0\) apenas depois da variação, a derivada funcional não se anula em geral. Isso é a realização, no canal cosmológico isolado, da distinção variacional estabelecida na Etapa 227.

## 4. Relação com as restrições

A variação em relação ao lapse/coeficiente \(\alpha_{\mathbf r}\) devolve \(G_{rs}\mathcal E_s\) antes da imposição das restrições. Substituir a restrição linear de lapse nesse estágio mistura modos e muda a dependência funcional; portanto, a ordem das operações precisa ser registrada. A restrição de shift e as equações de fundo não foram usadas para forçar a identidade.

## 5. Resultado e classificação

**Demonstrado:** a decomposição por partes e as derivadas variacionais para um canal (r,s) com coeficiente temporal geral C_rs, incluindo o caso C_rs=G_rs alpha_r.

**Não demonstrado:** que a soma de todos os canais da Etapa 224, somada ao bloco estático A da Etapa 225 e aos demais termos da ação, tenha essa forma isolada sem termos adicionais.

**Em aberto:** reconstruir o funcional residual completo, impor restrições na ordem correta e verificar se a soma dos canais pode ser absorvida por redefinição local invertível dos campos mais fronteiras.

## 6. Reprodução

Comando de reprodução: python verificadores/decomposicao-variacional-canal-shift-etapa228.py

O workflow executa quatro testes simbólicos. Não há inferência de equivalência entre as ações completas nesta etapa.
