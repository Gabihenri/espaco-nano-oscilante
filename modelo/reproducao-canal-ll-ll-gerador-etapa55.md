# Etapa 55 — reprodução independente de \(LL\to LL\) a partir dos vértices gerados

## 1. Objetivo

A etapa 54 implementou os vértices cúbico e quártico por diferenciação simbólica da ação. O primeiro teste físico da infraestrutura é reproduzir a amplitude \(LL\to LL\) a \(90^\circ\), publicada na etapa 49, sem inserir o valor final da amplitude no programa.

Usamos o benchmark:
\[
c_1=\frac12,\quad c_2=1,\quad
\Lambda_{\rm EFT}^4=100b,\quad Z=\frac9{10},
\]
\[
c_L^2=\frac{13}{15},\qquad c_T^2=\frac{43}{45}.
\]
Definimos \(b=k=1\), logo \(q_{\rm phys}=1\). A amplitude dimensional restaura o fator \(k^4/b\).

## 2. Cinemática e pernas

Os momentos externos, todos entrando nos vértices, são:
\[
\mathbf k_1=(1,0,0),\quad
\mathbf k_2=(-1,0,0),\quad
\mathbf k_3=(0,-1,0),\quad
\mathbf k_4=(0,1,0).
\]
As energias são:
\[
(\omega_1,\omega_2,\omega_3,\omega_4)
=c_L(1,1,-1,-1).
\]
As polarizações longitudinais físicas são cruzadas de forma consistente:
\[
\mathbf e_1=\hat x,\quad \mathbf e_2=-\hat x,\quad
\mathbf e_3=\hat y,\quad \mathbf e_4=-\hat y.
\]

## 3. Propagador interno completo

Para cada canal, calculamos o momento e a energia internos e somamos as três polarizações internas:
\[
\mathcal M_{\rm troca}
=-\sum_{\lambda=L,T_1,T_2}
\frac{V_{3,L}^{(\lambda)}V_{3,R}^{(\lambda)}}
{\Omega^2-c_\lambda^2Q^2}.
\]
O vetor longitudinal é \(\hat Q\); os dois vetores transversais formam uma base ortonormal perpendicular a \(\hat Q\). A soma não depende da escolha da base transversal, desde que ambos os modos sejam incluídos.

No canal \(s\), \(Q=0\) e a troca se anula. Nos canais \(t,u\), o script encontra:
\[
\mathcal M_t=\mathcal M_u=
\frac{6272}{710775}\frac{k^4}{b}.
\]
As contribuições internas transversais são individualmente nulas nesta geometria longitudinal coplanar; o modo longitudinal fornece toda a troca. Isso é um resultado do canal escolhido, não uma regra geral para outros canais.

## 4. Contato e amplitude total

O vértice quártico gerado simbolicamente fornece:
\[
\mathcal M_c=\frac{1496}{6075}\frac{k^4}{b}.
\]
A troca total:
\[
\mathcal M_{\rm troca}
=\frac{12544}{710775}\frac{k^4}{b}.
\]
Portanto:
\[
\boxed{
\mathcal M_{LL\to LL}^{\rm árvore}(90^\circ)
=\frac{187576}{710775}\frac{k^4}{b}
=0.26390348563188\frac{k^4}{b}.
}
\]
O valor coincide exatamente com a fração racional da etapa 49.

## 5. Verificação computacional

O script importa diretamente \`gerador_vertices_eft_etapa54.py\`. Não contém as frações de contato, troca ou amplitude total como dados de entrada: elas aparecem apenas em asserts finais para comparação.

Os testes confirmam:
- contato quártico;
- troca \(s\);
- trocas \(t,u\);
- soma total;
- soma explícita dos três modos internos \(L,T_1,T_2\).

A execução local terminou com código de saída zero e todos os asserts passaram.

## 6. Classificação

**Reproduzido independentemente:** o canal \(LL\to LL\) da etapa 49, a \(90^\circ\), usando os vértices gerados diretamente da ação e somando os três modos internos.

**Não demonstrado:** canais com polarizações transversais externas, matriz angular completa, projeção em ondas parciais, unitariedade perturbativa ou cutoff físico. A reprodução de um canal não valida automaticamente as amplitudes das etapas 47–52.

## 7. Próxima etapa

Usar o mesmo gerador para \(TT\to TT\) com polarizações explícitas e reproduzir o resultado transversal anterior. Em seguida, testar \(TT\leftrightarrow LL\) com velocidades distintas e energia comum, antes de ampliar a matriz de canais.
