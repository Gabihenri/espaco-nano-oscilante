# Etapa 61 — matriz angular multicanal TT–LL

## Objetivo e convenções

Combinar os resultados angulares das etapas 59 e 60 numa matriz multicanal, verificando as amplitudes reversas por cálculo independente.

Benchmark:
\[
c_1=\frac12,\quad c_2=1,\quad
\Lambda_{\rm EFT}^4=100b,\quad Z=\frac9{10},
\]
\[
c_T^2=\frac{43}{45},\qquad c_L^2=\frac{13}{15},
\qquad p/k=\sqrt{1677}/39.
\]
Usamos unidades \(k^4/b\), \(c=\cos\theta\), e a base ordenada
\[
(TT_{zz},\ TT_{tt},\ TT_{tz}^{(+)},\ LL),
\qquad
|TT_{tz}^{(+)}\rangle=(|t,z\rangle+|z,t\rangle)/\sqrt2.
\]

## Elementos da matriz

Defina:
\[
A(c)=\frac{8(50625c^2+136969)}{1279395},
\]
\[
B(c)=\frac{8(79335c^2+253747)}{7053075},
\]
\[
D(c)=\frac{8(222750c^4+476645c^2+238607)}{6396975},
\]
\[
F(c)=\frac{16c(4250475c^2+9421109)}{275069925},
\]
\[
C(c)=-\frac{8(61865505c^4+71243676c^2-133586405)}
{2132325(1677c^2-1681)},
\]
\[
E(c)=\frac{8(2993021138250c^8-3829980704745c^6
-10763907640543c^4+21066310928993c^2-9465468537603)}
{27720225(1677c^2-1681)^2},
\]
\[
G(c)=\frac{14792(24750c^4+74045c^2+23447)}{1081088775}.
\]

A matriz obtida é:
\[
\boxed{
\mathcal M(c)=
\begin{pmatrix}
A&B&0&C\\
B&D&0&E\\
0&0&F&0\\
C&E&0&G
\end{pmatrix}.
}
\]

## Verificação independente da reciprocidade

Não presumimos a igualdade entre processos diretos e reversos. O script calcula separadamente:
\[
TT_{zz}\to LL,\quad LL\to TT_{zz},
\]
\[
TT_{tt}\to LL,\quad LL\to TT_{tt},
\]
e as duas orientações do canal misto. SymPy confirma:
\[
M_{TT_{zz},LL}=M_{LL,TT_{zz}}=C(c),
\]
\[
M_{TT_{tt},LL}=M_{LL,TT_{tt}}=E(c),
\]
\[
M_{TT_{tz}^{(+)},LL}=M_{LL,TT_{tz}^{(+)}}=0.
\]
Todas as 16 diferenças \(\mathcal M_{ij}-\mathcal M_{ji}\) são identicamente nulas no benchmark.

## Determinante e ângulo reto

O determinante fatoriza como
\[
\det\mathcal M(c)=F(c)[A(c)D(c)-B(c)^2]G(c)
-F(c)[A(c)E(c)^2-2B(c)C(c)E(c)+D(c)C(c)^2].
\]
A forma expandida fatorada pelo verificador contém um fator explícito \(c\). Portanto, em \(c=0\), o estado misto desacopla e a matriz fica singular. Isso é uma consequência da regra de seleção/paridade na base escolhida, não um polo da amplitude.

Os denominadores herdados dos canais \(TT\leftrightarrow LL\) contêm \(1677c^2-1681\), que não zera para \(|c|\le1\). Isso exclui polos reais desses denominadores no intervalo angular físico; não é uma prova de regularidade de qualquer parametrização de helicidade futura.

## Testes reproduzíveis

O verificador independente:
1. contém o gerador de vértices da etapa 54;
2. monta as amplitudes de contato e trocas \(s,t,u\);
3. calcula diretamente os processos reversos;
4. verifica a simetria de toda a matriz;
5. confirma a anulação dos canais mistos longitudinais;
6. fatoriza o determinante.

Execução SymPy concluída com código de saída zero.

## Classificação e limitações

**Demonstrado neste benchmark:** matriz angular \(4\times4\) na base linear especificada, reciprocidade de todos os canais, e as regras de seleção do estado transversal misto.

**Ainda não demonstrado:** projeção em ondas parciais, matriz de helicidades completa em convenção rotacional consistente, fatores de fluxo e densidade de estados para velocidades distintas, tratamento final de estados idênticos, loops ou unitariedade perturbativa. A simetria da matriz angular não é, por si, condição suficiente de unitariedade.

## Próxima etapa

Construir uma base de helicidades com convenções contínuas de fase e projetar as amplitudes em ondas parciais usando funções de Wigner apropriadas aos spins/polarizações dos estados compostos. Antes de interpretar autovalores, incluir fatores cinemáticos de fluxo, velocidades de grupo e simetrização de Bose.
