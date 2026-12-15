# Etapa 63 — primeiros canais ausentes: TT antissimétrico e TL

## Estado do repositório

HEAD de `main` verificado antes do cálculo: `0fabe9156b4fb0395783be6daadc33027055ead4`.

## Benchmark

Mantemos o benchmark das etapas 59–61:
\[
c_1=\frac12,\quad c_2=1,\quad
\Lambda_{\rm EFT}^4=100b,\quad Z=\frac9{10},
\]
\[
c_T^2=\frac{43}{45},\qquad c_L^2=\frac{13}{15},
\qquad \frac pk=\sqrt{\frac{c_T^2}{c_L^2}}
=\frac{\sqrt{1677}}{39}.
\]
Usamos \(k=b=1\), \(c=\cos\theta\), \(\hat n=(c,\sqrt{1-c^2},0)\) e \(\hat t=(-\sqrt{1-c^2},c,0)\). As amplitudes são dadas em unidades \(k^4/b\).

## 1. Canal transversal antissimétrico

Definimos
\[
TT_{yz}^{(-)}=\frac{|y,z\rangle-|z,y\rangle}{\sqrt2}.
\]
O cálculo direto dos vértices de contato e das trocas \(s,t,u\) fornece
\[
\boxed{
\mathcal M_{TT_{yz}^{(-)}\to TT_{yz}^{(-)}}(c)
=-\frac{32(431505c^2-90992)}{275069925}.
}
\]
Esse canal não é nulo em geral. Portanto, não pode ser removido apenas porque o estado simétrico \(TT_{yz}^{(+)}\) desacopla em certas configurações.

## 2. Canal misto TL com polarização transversal fora do plano

Para o estado inicial com polarização transversal \(z\) e o parceiro longitudinal, e o estado final transportado para \((\hat n,-\hat n)\), obtemos
\[
\boxed{
\begin{aligned}
\mathcal M_{TL_z\to TL_z}(c)
={}&\frac{8}{6403371975(\sqrt{1677}c+41)}
\big[\,
109095525\sqrt{1677}c^4
-122523555\sqrt{1677}c^3\\
&+8204669550c^3
-2261431662c^2
+299765011\sqrt{1677}c^2\\
&+49035391\sqrt{1677}c
+9124105328c
-758171098
+14032434\sqrt{1677}
\big].
\end{aligned}
}
\]
O processo reverso foi calculado com os momentos e polarizações longitudinais alinhados aos respectivos momentos físicos. A diferença simbólica entre as duas amplitudes é zero.

A conversão entre polarização transversal fora do plano e transversal no plano neste canal misto satisfaz
\[
\boxed{\mathcal M_{TL_z\to TL_t}(c)=0.}
\]
É uma regra de seleção da geometria coplanar e da base usada; não a extrapolamos a outras bases.

## 3. Verificação computacional

O script standalone inclui os vértices cúbico e quártico e soma contato mais trocas \(s,t,u\). SymPy confirma:
- a expressão fechada do canal \(TT_{yz}^{(-)}\);
- igualdade entre \(TL_z\to TL_z\) e o processo reverso;
- anulação de \(TL_z\to TL_t\).

Execução concluída com código de saída zero.

## 4. Escopo e limitações

**Demonstrado nesta etapa:** dois elementos adicionais calculados diretamente da ação, uma relação de reciprocidade e uma regra de seleção.

**Ainda não demonstrado:** os canais \(TL_t\), \(LT\), conversões \(TL\leftrightarrow LT\), matriz completa dos nove estados ordenados, relações de Bose em todos os setores, transformação helicoidal e ondas parciais.

O resultado não é ainda uma matriz multicanal completa e não fornece um limite de unitariedade.

## Próxima etapa

Calcular os canais \(LT\) e as conversões \(TL\leftrightarrow LT\), comparando as amplitudes após a troca dos rótulos e dos momentos. Em seguida completar as entradas que conectam os estados mistos à sub-base \(TT\) e \(LL\).


## Correção posterior — auditoria cinemática da etapa 66

A amplitude do canal puramente transversal TT antissimétrico permanece válida: os dois estados têm velocidades iguais e momentos opostos de mesmo módulo.

**Os resultados dos canais mistos TL desta etapa ficam invalidados.** O estado misto foi parametrizado com módulos k e p diferentes para os dois momentos, embora em um estado de centro de massa os vetores espaciais devam ser opostos e ter o mesmo módulo. Assim, o par usado não conservava momento espacial. A função de amplitude não impunha essa conservação automaticamente.

Não usar a expressão TL_z para TL_z, sua reciprocidade ou a regra de seleção desta etapa. Ver a correção em modelo/correcao-cinematica-mistos-etapa66.md.
