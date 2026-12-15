# Auditoria off-shell/on-shell da derivada temporal de B — Etapa 223

## 1. Pergunta

A expressão para \(\dot B\) usada na fonte variacional é uma identidade funcional geral ou já utiliza a equação linear de movimento do modo escalar?

A distinção é essencial: uma comparação entre fontes avaliada apenas em soluções não identifica, por si só, uma identidade entre os funcionais antes de impor as equações de movimento.

## 2. Estrutura bilinear auditada

Cada canal de Fourier de \(B\) é bilinear entre um modo que entra pelo lapse e outro que entra pelo shift. A dependência do segundo modo pode ser agrupada, sem fixar coeficientes constantes, na forma

\[
B_{12}(t)=C(t)Q_1(t)F_2(t),\qquad
F_2=\dot{\bar\phi}\dot Q_2+W(t)Q_2.
\]

Aqui \(C(t)\) reúne fatores geométricos, de polarização e de Fourier; \(W(t)\) reúne os termos sem \(\dot Q_2\), inclusive a contribuição proporcional ao lapse. Essa escrita é uma forma estrutural genérica do canal bilinear, não uma substituição dos kernels completos por um único modo.

A EOM linear do modo 2 é

\[
\mathcal E_2=\ddot Q_2+3H\dot Q_2+\omega_2^2 Q_2.
\]

## 3. Identidade algébrica

Derivando \(B_{12}\) sem impor a EOM, a derivada contém o termo

\[
C Q_1\dot{\bar\phi}\ddot Q_2.
\]

Ao usar a EOM para substituir

\[
\ddot Q_2=-3H\dot Q_2-\omega_2^2Q_2,
\]

obtém-se a expressão on-shell. A diferença entre as duas expressões é exatamente

\[
\boxed{
\left.\dot B_{12}\right|_{\rm off}
-
\left.\dot B_{12}\right|_{\rm on}
=C Q_1\dot{\bar\phi}\,\mathcal E_2.
}
\]

A identidade não exige que \(C,W,H,\dot{\bar\phi}\) sejam constantes. O verificador simbólico mantém essas funções temporais arbitrárias.

## 4. Verificação reproduzível

O script \`verificadores/auditoria-off-shell-B-etapa223.py\` usa SymPy para:
1. derivar \(B_{12}\) sem substituir acelerações;
2. construir a versão on-shell por substituição da EOM;
3. fatorar a diferença e compará-la com \(C Q_1\dot{\bar\phi}\mathcal E_2\);
4. confirmar que a diferença se anula ao impor a EOM.

O teste é algébrico e não depende de malha temporal, ajuste de coeficientes ou solução numérica.

## 5. Resultado e interpretação

**Demonstrado simbolicamente no canal bilinear genérico:** a passagem da derivada off-shell para a expressão on-shell introduz um termo explicitamente proporcional à EOM do modo cuja aceleração foi eliminada.

**Consequência metodológica:** a expressão on-shell usada nas etapas anteriores é adequada para comparar fontes avaliadas em soluções que satisfazem a EOM, mas não pode ser promovida automaticamente a identidade funcional fora da camada de movimento. Uma eventual redução do resíduo ADM–ação módulo EOM precisa manter esse termo explícito e incluir todos os canais de Fourier, além das variações dos demais campos.

**Não demonstrado nesta etapa:** que o resíduo total \(\Delta_0\) seja uma combinação das EOM; que a identidade genérica acima esgote todos os termos off-shell do funcional completo; ou que as fontes ADM e variacional sejam equivalentes após integração por partes e condições de contorno.

## 6. Próximo passo

Construir a expressão off-shell completa de \(B\) para a tríade de Fourier, somando todos os canais com seus sinais e fatores de simetria, e só então comparar a diferença completa com a combinação das EOM dos dois modos. Não impor soluções antes dessa comparação.
