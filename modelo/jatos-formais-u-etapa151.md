# Etapa 151 — motor exato de jatos formais em u

## Escopo

Foi implementada uma representação truncada
\[
A(u)=a_0+a_1u+\cdots+a_Nu^N
\]
com coeficientes simbólicos SymPy. A implementação inclui soma, produto por convolução, inverso, divisão, raiz quadrada formal e derivada em \(u\).

As recorrências centrais são:

**Produto**
\[
(ab)_n=\sum_{j=0}^{n}a_jb_{n-j}.
\]

**Inverso**, para \(a_0\ne0\):
\[
b_0=a_0^{-1},\qquad
b_n=-a_0^{-1}\sum_{k=1}^{n}a_kb_{n-k}.
\]

**Raiz quadrada**, escolhida uma raiz \(b_0=\sqrt{a_0}\ne0\):
\[
b_n=\frac{a_n-\sum_{k=1}^{n-1}b_kb_{n-k}}{2b_0}.
\]

**Derivada**
\[
\frac{dA}{du}=\sum_{n=0}^{N-1}(n+1)a_{n+1}u^n.
\]

## Verificações

O script contém testes simbólicos exatos de:
1. identidade entre uma série e seu inverso;
2. ramo formal positivo de \(\sqrt{(1+u)^2}\);
3. divisão de uma série com coeficientes em \(\mathbb Q(\sqrt3)\) por ela mesma;
4. regra de derivação;
5. reconstrução exata de uma série não trivial a partir do quadrado de sua raiz formal.

Os testes foram executados localmente e passaram até ordem seis, sem aritmética de ponto flutuante.

## Limite do resultado

Esta etapa entrega uma infraestrutura algébrica validada, mas ainda não a propagação completa do modelo físico. Em particular, não foram ainda convertidos para jatos todos os elementos: solução cinemática \(S_0\), normalizações vetoriais, polarizações, matrizes do vértice e derivada angular dual.

Portanto, **nenhuma das candidatas para \(c_4\) ou \(c_6\) é promovida a identidade exata nesta etapa**.

## Classificação

- **Demonstrado por recorrências:** fórmulas formais de produto, inverso e raiz quadrada, sob as condições indicadas.
- **Verificado simbolicamente:** implementação e testes exatos em \(\mathbb Q(\sqrt3)\).
- **Em aberto:** acoplamento do motor de jatos à geometria e ao vértice; prova exata de \(c_4,c_6\).

## Próxima etapa

Representar os escalares cinemáticos como jatos em \(u\), incluindo a ramificação correta das raízes. Em seguida, propagar jatos vetoriais/matriciais e uma variável dual para \(\theta\), sem perder a extensão assinada.
