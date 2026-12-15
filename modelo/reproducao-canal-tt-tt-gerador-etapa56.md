# Etapa 56 — reprodução independente de \(TT\to TT\)

## 1. Objetivo e benchmark

A etapa 55 reproduziu \(LL\to LL\) com vértices gerados da ação. Aqui repetimos o teste no canal transversal, para verificar se a mesma infraestrutura reproduz a amplitude angular \(TT\to TT\) da etapa 48.

Mantemos:
\[
c_1=\frac12,\quad c_2=1,\quad
\Lambda_{\rm EFT}^4=100b,\quad Z=\frac9{10},
\]
\[
c_T^2=\frac{43}{45},\qquad c_L^2=\frac{13}{15}.
\]
Usamos \(b=k=1\) na avaliação simbólica e restauramos \(k^4/b\) no resultado.

## 2. Cinemática e polarizações

Todos os momentos entram nos vértices:
\[
\mathbf k_1=(1,0,0),\quad \mathbf k_2=(-1,0,0),
\]
\[
\mathbf k_3=(0,-1,0),\quad \mathbf k_4=(0,1,0).
\]
As energias são:
\[
(\omega_1,\omega_2,\omega_3,\omega_4)
=c_T(1,1,-1,-1).
\]
As polarizações transversais são:
\[
\mathbf e_1=\mathbf e_2=\mathbf e_3=\mathbf e_4=\hat z.
\]
Esta configuração corresponde a espalhamento a \(90^\circ\), com momentos no plano \(xy\).

## 3. Propagação dos modos internos

Em cada canal de troca, somamos explicitamente as três polarizações internas:
\[
\mathcal M_{\rm troca}
=-\sum_{\lambda=L,T_1,T_2}
\frac{V_{3,L}^{(\lambda)}V_{3,R}^{(\lambda)}}
{\Omega^2-c_\lambda^2Q^2}.
\]
A base interna é ortonormal, com um vetor paralelo a \(\mathbf Q\) e dois perpendiculares.

O canal \(s\) tem \(\mathbf Q=0\) e a corrente se anula. Nos canais \(t,u\), as duas contribuições transversais internas também se anulam nesta configuração particular. O modo longitudinal fornece:
\[
\mathcal M_t=\mathcal M_u=
\frac{61952}{6396975}\frac{k^4}{b}.
\]

## 4. Contato e amplitude total

O contato gerado pelo vértice quártico é:
\[
\mathcal M_c=\frac{15256}{18225}\frac{k^4}{b}.
\]
A soma das trocas é:
\[
\mathcal M_e=\frac{123904}{6396975}\frac{k^4}{b}.
\]
Logo:
\[
\boxed{
\mathcal M_{TT\to TT}^{\rm árvore}(90^\circ)
=\frac{1095752}{1279395}\frac{k^4}{b}
}
\]
\[
\boxed{
\mathcal M_{TT\to TT}^{\rm árvore}(90^\circ)
\simeq0.856461061673682\frac{k^4}{b}.
}
\]
O resultado coincide numericamente com o valor publicado na etapa 48.

## 5. Verificação computacional

O script importa o gerador da etapa 54 e constrói contato e trocas por diferenciação simbólica. As frações do resultado da etapa 48 aparecem somente em asserts de comparação, não como entradas do cálculo.

Foram verificados:
- contato quártico;
- trocas \(s,t,u\);
- soma total;
- contribuições dos modos internos \(L,T_1,T_2\) em \(t,u\).

A execução SymPy local terminou sem erros e todos os asserts passaram.

## 6. Classificação e limites

**Reproduzido independentemente:** um canal \(TT\to TT\) a \(90^\circ\), com polarizações externas \(\hat z\), no benchmark indicado.

**Não demonstrado:** amplitudes para a segunda polarização transversal em toda a esfera, canais mistos, matriz completa, projeção em ondas parciais, unitariedade perturbativa ou cutoff físico. O anulamento dos modos transversais internos é específico desta configuração.

## 7. Próxima etapa

Recalcular \(TT\leftrightarrow LL\) com o mesmo gerador, usando momentos externos com módulos diferentes para satisfazer a conservação de energia quando \(c_T\ne c_L\). Depois, verificar reciprocidade e normalização de estados antes de formar a matriz de canais.
