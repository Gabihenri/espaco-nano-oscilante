# Conversão \(TT\leftrightarrow LL\) a \(90^\circ\) — etapa 50

## 1. Escopo e benchmark

Calculamos as amplitudes de conversão entre dois modos transversais e dois longitudinais no centro de massa, no limite local de fundo congelado. A gravidade dinâmica, a expansão cosmológica durante a colisão, loops e operadores de derivadas superiores estão desligados.

\[
F=-\frac12I_1+\frac{c_1}{\Lambda_{\rm EFT}^4}I_1^2+
\frac{c_2}{\Lambda_{\rm EFT}^4}I_2,
\]
\[
c_1=\frac12,\quad c_2=1,\quad
\Lambda_{\rm EFT}^4=100b,\quad Z=\frac9{10},
\]
\[
c_T^2=\frac{43}{45},\qquad c_L^2=\frac{13}{15}.
\]

## 2. Cinemática fisicamente elástica

Para \(TT\to LL\), os modos transversais iniciais têm momento \(k\) e energia \(c_Tk\). Os modos longitudinais finais têm momento \(p\) e energia \(c_Lp\). Conservação de energia exige
\[
2c_Tk=2c_Lp,
\quad
r\equiv\frac pk=\frac{c_T}{c_L}
=\sqrt{\frac{1677}{1755}}=\frac{\sqrt{1677}}{39}
\simeq1.050030525.
\]

Escolhemos os momentos físicos iniciais em \(\pm\hat x\), os finais em \(\pm\hat y\), e ângulo \(90^\circ\). As polarizações transversais iniciais são \(\hat z\); as longitudinais finais são paralelas aos respectivos momentos físicos. As pernas finais são cruzadas nos vértices: momento e energia trocam de sinal, mas a convenção de polarização do estado físico é mantida.

Para o processo reverso \(LL\to TT\), os módulos iniciais e finais são trocados de acordo com a mesma relação de conservação de energia.

## 3. Vértices e propagadores

Usamos as matrizes bilineares
\[
(A_a)_{ij}=iq_{\rm phys}(k_{ai}e_{aj}+e_{ai}k_{aj}),
\]
\[
(D_{ab})_{ij}=-(k_{ai}k_{bj}+k_{bi}k_{aj})
(\mathbf e_a\cdot\mathbf e_b)
+\omega_a\omega_b(e_{ai}e_{bj}+e_{bi}e_{aj}).
\]
O vértice cúbico soma as três atribuições possíveis da perna linear \(A\):
\[
V_3(a,b,c)=\frac{2}{\Lambda_{\rm EFT}^4Z^{3/2}}
\sum_{\rm cyc}\left[
c_1\operatorname{Tr}A_a\operatorname{Tr}D_{bc}
+c_2\operatorname{Tr}(A_aD_{bc})
\right].
\]
O contato quártico soma as três partições dos quatro estados:
\[
V_4=\frac{2}{\Lambda_{\rm EFT}^4Z^2}
\sum_{(ab)(cd)}
\left[c_1\operatorname{Tr}D_{ab}\operatorname{Tr}D_{cd}
+c_2\operatorname{Tr}(D_{ab}D_{cd})\right].
\]
Para \(Q\ne0\), o propagador interno é separado em um modo longitudinal e dois transversais, com denominadores \(\Omega^2-c_L^2Q^2\) e \(\Omega^2-c_T^2Q^2\). Para \(Q=0\), os três componentes espaciais são degenerados e o propagador foi tratado sem projetor longitudinal privilegiado.

A convenção dos fatores de Feynman é \(\mathcal M_{\rm troca}=-V_LV_R/D\).

## 4. Resultado \(TT\to LL\)

Restaurando a escala externa \(k\), todas as amplitudes abaixo são coeficientes de \(k^4/b\).

Contato:
\[
\boxed{
\mathcal M_c^{TT\to LL}
=-\frac{68456}{236925}\frac{k^4}{b}
\simeq-0.2889353171\frac{k^4}{b}.
}
\]

Troca no canal \(s\):
\[
\mathcal M_s=0.
\]

Canais cruzados:
\[
\boxed{
\mathcal M_t=\mathcal M_u
=-\frac{30976}{6725025}\frac{k^4}{b}
\simeq-0.00460607953\frac{k^4}{b}.
}
\]
Logo:
\[
\boxed{
\mathcal M_{\rm troca}
=-\frac{61952}{6725025}\frac{k^4}{b}
\simeq-0.00921215906\frac{k^4}{b}.
}
\]

Amplitude árvore:
\[
\boxed{
\mathcal M_{TT\to LL}
=-\frac{5213128}{17485065}\frac{k^4}{b}
\simeq-0.2981474761\frac{k^4}{b}.
}
\]

O sinal negativo depende da convenção de fase escolhida para os estados longitudinais. Uma re-fase de um estado externo pode mudar o sinal da entrada fora da diagonal; probabilidades e autovalores físicos devem ser avaliados após a normalização consistente da matriz de canais.

## 5. Reciprocidade \(LL\to TT\)

Repetindo o cálculo com os modos longitudinais no estado inicial e os transversais no estado final, usando os momentos correspondentes à mesma energia total:
\[
\boxed{
\mathcal M_{LL\to TT}
=-\frac{5213128}{17485065}\frac{k^4}{b}
}
\]
na convenção de fase e normalização de pernas adotada no verificador.

A igualdade das duas entradas é a reciprocidade esperada neste benchmark real e sem absorção, antes da normalização adicional de fluxo. Ela é uma verificação interna do cálculo, não uma demonstração da unitariedade da matriz \(S\).

## 6. Limites da conclusão

**Derivado no truncamento e cinemática especificados:** contato, trocas \(s,t,u\), amplitudes de conversão nos dois sentidos, e igualdade sob reversão do processo.

**Verificado simbolicamente:** relação \(p/k=c_T/c_L\), contrações matriciais, coeficientes racionais e reciprocidade entre os processos.

**Ainda não demonstrado:** todos os estados transversais independentes, matriz completa de canais, normalização de fluxo/densidade de estados para velocidades distintas, ondas parciais, loops, unitariedade perturbativa, cutoff físico ou estabilidade cosmológica com gravidade dinâmica.

Não se deve comparar diretamente os módulos das entradas diagonais e fora da diagonal como se já fossem elementos de uma matriz de espalhamento normalizada.

## 7. Próxima etapa

Construir a matriz de canais com os dois estados transversais independentes e o estado longitudinal, incluir os fatores de fluxo e densidade de estados específicos de cada velocidade, e só então estudar autovalores e limites de unitariedade.
