# Etapa 153 — álgebra de paridade, duais e contrações matriciais

## Objetivo

Preparar a propagação da expansão por vetores de onda, polarizações e vértice, preservando os termos ímpares em z.

## Álgebra par/ímpar

Representamos
\[
f(z)=f_e(u)+z f_o(u),\qquad u=z^2.
\]
Para \(f=a+zb\) e \(g=c+zd\):
\[
fg=(ac+u bd)+z(ad+bc).
\]
Quando \(a^2-u b^2\) tem termo constante não nulo:
\[
(a+zb)^{-1}=\frac{a-zb}{a^2-u b^2}.
\]
Isso mantém o ramo assinado sem substituir z por \(\sqrt u\).

## Variável dual angular

Cada quantidade é representada por
\[
X(\theta)=X_0+\theta X_1,\qquad \theta^2=0.
\]
As regras incluem
\[
(XY)_1=X_1Y_0+X_0Y_1,\qquad
(X^{-1})_1=-X_0^{-1}X_1X_0^{-1}.
\]
Para uma raiz quadrada par:
\[
(\sqrt X)_1=\frac{X_1}{2\sqrt{X_0}}.
\]

## Operações implementadas

- Jatos com coeficientes simbólicos via motor da Etapa 151;
- extensão quadrática par/ímpar \(f_e+zf_o\);
- duais de primeira ordem em \(\theta\);
- vetores, produtos internos, normas e normalização;
- matrizes externas, produto matricial, traço e contrações da forma do vértice.

## Testes incluídos

O verificador contém testes simbólicos exatos para:
1. multiplicação e inversão na álgebra \(z^2=u\);
2. regra do produto e derivada de inverso para duais;
3. derivada da norma e normalização vetorial;
4. produtos matriciais e contrações do vértice em dados de teste.

**Estado de execução:** o script foi publicado e relido no GitHub. Nesta etapa não foi possível executar o arquivo diretamente de um checkout do repositório; portanto, os testes estão implementados, mas não são declarados como aprovados por execução.

## Auditoria de importação da Etapa 152

Foi identificado que o carregamento dinâmico do motor com importlib não registrava o módulo em sys.modules antes de executar a declaração dataclass. Isso pode causar falha durante a criação da classe. O verificador da Etapa 152 foi corrigido para registrar explicitamente o módulo antes de exec_module e o arquivo corrigido foi relido do repositório.

## Limite científico

Os testes desta etapa são estruturais. Ainda não foram substituídos os vetores de teste pelos vetores físicos do problema, nem calculados \(c_4,c_6\). Nenhuma conjectura PSLQ foi promovida a identidade.

## Classificação

- **Identidades algébricas:** regras da extensão \(z^2=u\) e dos duais.
- **Implementado:** operações vetoriais, normalização e contrações matriciais.
- **Em aberto:** integração dos dados cinemáticos reais e derivação exata dos coeficientes do vértice.

## Próximo passo

Construir \(p,q,s,r,q-s\) como jatos de paridade e duais, inserir as polarizações físicas e obter a série do vértice em \(u\).
