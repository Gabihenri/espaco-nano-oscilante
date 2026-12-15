# Etapa 67 — bloco de polarizações mistos com cinemática corrigida

## Escopo

Benchmark:
\[
c_T^2=43/45,\quad c_L^2=13/15,\quad
c_1=1/2,\quad c_2=1,\quad \Lambda_{\rm EFT}^4=100b,\quad Z=9/10.
\]
O cálculo usa o gerador da etapa 54, com contato e trocas s,t,u. Todos os estados são montados no centro de massa com momentos opostos e módulos iguais dentro de cada par. As transições inelásticas usam o módulo final determinado pela conservação de energia.

## Resultados do bloco elástico misto

Definindo \(c=\cos\theta\), \(R=\sqrt{1677}\):
\[
\mathcal M(TL_z\to TL_z)=
-\frac{8P_z(c)}{2132325(43c+2+R)},
\]
onde
\[
\begin{aligned}
P_z(c)={}&1416825c^4-1415445c^3+59220Rc^3-5844Rc^2\\
&+3418817c^2+1030859c+60788Rc-3426R+80170.
\end{aligned}
\]

Para a polarização transversal no plano:
\[
\mathcal M(TL_t\to TL_t)=
-\frac{8P_t(c)}{2132325(1677c^2-8c+82Rc+1673)},
\]
com
\[
\begin{aligned}
P_t(c)={}&124517250c^6-95002650c^5+8391150Rc^5
-2336474Rc^4+424194829c^4\\
&+124862193c^3+6483449Rc^3-72187287c^2
+2592703Rc^2\\
&-5259607Rc-70222443c-82772168-1242033R.
\end{aligned}
\]

Na geometria coplanar usada:
\[
\boxed{\mathcal M(TL_z\to TL_t)=0,\qquad
\mathcal M(TL\to LT)=0.}
\]
Estas são regras de seleção verificadas para esta configuração e convenção de polarização, não teoremas para qualquer cinemática.

## Transições inelásticas

\[
\frac{r_{TT\to TL}}{k}=\frac{2c_T}{c_T+c_L}
=\frac{2\sqrt{215}}{\sqrt{215}+\sqrt{195}},
\]
\[
\frac{r_{LL\to TL}}{k}=\frac{2c_L}{c_T+c_L}
=\frac{2\sqrt{195}}{\sqrt{215}+\sqrt{195}}.
\]
Foram calculadas diretamente as amplitudes \(TT_{zz}\to TL_t\), \(TT_{yy}\to TL_t\) e \(LL\to TL_t\); as expressões fatoradas exatas são impressas pelo verificador.

## Auditorias

O verificador confirma conservação da soma dos quatro momentos espaciais e das quatro energias assinadas; reciprocidade para \(TL_z\to TL_z\), \(TL_t\to TL_t\), \(TT_{zz}\to TL_t\), \(TT_{yy}\to TL_t\) e \(LL\to TL_t\); e os dois zeros coplanares acima.

A execução local do SymPy terminou com código zero. O script usa o arquivo verificadores/gerador_vertices_eft_etapa54.py, já presente no repositório.

## Limitações

Este resultado não completa a matriz de nove canais. Ainda faltam combinações de polarizações, canais antissimétricos, a base helicoidal completa e uma auditoria sistemática das relações de Bose para todos os elementos. Não foram calculadas ondas parciais nem limites de unitariedade.

Os resultados mistos das etapas 63–65 permanecem invalidados conforme a etapa 66; esta etapa substitui apenas os canais explicitamente recalculados aqui.
