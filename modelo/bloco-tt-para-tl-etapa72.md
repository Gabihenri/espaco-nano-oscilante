# Etapa 72 — bloco ordenado TT para TL

## Escopo e convenções

Esta etapa completa os seis elementos restantes para as entradas tensorias ordenadas \(TT_{yy},TT_{yz},TT_{zy}\) e as saídas \(TL_t,TL_z\). O elemento \(TT_{zz}\to TL_t\) foi calculado na etapa 71; \(TT_{zz}\to TL_z=0\).

Benchmark:
\[
c_T^2=43/45,\quad c_L^2=13/15,\quad c_1=1/2,\quad c_2=1,\quad
\Lambda_{\rm EFT}^4=100b,\quad Z=9/10.
\]
Defina \(c=\cos\theta\), \(R=\sqrt{1677}\), \(n=(c,\sqrt{1-c^2},0)\), \(t=(-\sqrt{1-c^2},c,0)\).
A entrada transversal usa \(y,z\); a saída tensorial/mista usa \(t,z\).
Para \(TT\to TL\):
\[
r/k=2c_T/(c_T+c_L)=2\sqrt{215}/(\sqrt{215}+\sqrt{195}).
\]

## Elementos calculados

As amplitudes estão em unidades \(k^4/b\), com pernas externas ordenadas e convenção de fases igual à do verificador.

\[
\mathcal M(TT_{yy}\to TL_t)=
-\frac{688c\sqrt{1-c^2}\,N_{yy,t}(c)}
{164025\,D_{yy,t}(c)},
\]
onde
\[
\begin{aligned}
N_{yy,t}={}&(2211483886969500R+90562897852069500)c^6\\
&-(6295180090911291+153723982389219R)c^4\\
&-(259248068410403778+6330660121946822R)c^2\\
&+4272900151953881R+174980347956376197,
\end{aligned}
\]
\[
D_{yy,t}=(1299428751178116+31731159378204R)c^4
-(2599535619693881+63478877916959R)c^2
+31747717438499R+1300106823458981.
\]
\[
\mathcal M(TT_{yy}\to TL_z)=0,\qquad
\mathcal M(TT_{yz}\to TL_t)=0,\qquad
\mathcal M(TT_{zy}\to TL_t)=0.
\]

\[
\mathcal M(TT_{yz}\to TL_z)=
-\frac{16\sqrt{1-c^2}\,N_{yz,z}(c)}
{7053075(c^2-1)D_{yz,z}(c)},
\]
com
\[
\begin{aligned}
N_{yz,z}={}&(13203335502000R+540692307063450)c^6\\
&+(29647760293575R+1214111083937130)c^5\\
&+(37829137070562R+1549148211060615)c^4\\
&+(1486453408574319+36298173466703R)c^3\\
&-(805741908287466+19675664440430R)c^2\\
&-(65948089264450R+2700652762297065)c\\
&-31358963620640R-1284186880265151,
\end{aligned}
\]
\[
\begin{aligned}
D_{yz,z}={}&(230886006R+9455056806)c^2\\
&+(461832247R+18912580307)c\\
&+9457523419+230946239R.
\end{aligned}
\]

\[
\mathcal M(TT_{zy}\to TL_z)=
-\frac{8\sqrt{1-c^2}\,N_{zy,z}(c)}
{7053075(c^2-1)D_{zy,z}(c)},
\]
onde
\[
\begin{aligned}
N_{zy,z}={}&(54102239045100R+2215551133748700)c^7\\
&-(7191160776209880+175603174674840R)c^6\\
&+(276529674810387R+11324241035595567)c^5\\
&-(12440608556758665+303789954923305R)c^4\\
&+(2791053696733146+68156274733030R)c^3\\
&+(350875833146482+14368875828112050)c^2\\
&-(398805883825193R+16331568224742201)c\\
&+5263618020020475+128534939028107R,
\end{aligned}
\]
\[
\begin{aligned}
D_{zy,z}={}&(473041452R+19371610596)c^3\\
&-58125516944c^2-1419385280Rc^2\\
&+(1419646235R+58136203433)c\\
&-473302409R-19382297003.
\end{aligned}
\]

## Auditoria

O verificador monta vértices cúbicos e quárticos a partir do gerador simbólico da etapa 54, soma contato e trocas \(s,t,u\), e calcula separadamente cada processo reverso. Em cada elemento foram testados:
- conservação dos quatro momentos;
- conservação da energia assinada;
- igualdade direta/reversa na convenção adotada.

SymPy terminou com código de saída zero.

## Interpretação limitada

Os zeros fora da diagonal obtidos aqui são resultados para esta geometria coplanar e esta base linear, não regras gerais de seleção. A matriz ainda não está completa: faltam as saídas \(LT\), os acoplamentos com o canal tensorial antissimétrico e a organização consistente de todos os canais de Bose/helicidade. Não se iniciou projeção em ondas parciais nem análise de unitariedade.
