# Integrandos espectrais e conservação por modo

**Data:** 15/12/2026

Derivamos da ação do escalar livre minimamente acoplado as contribuições espectrais de densidade e pressão. Com \(v=a\varphi\), \(\mathcal H=a'/a\) e \(q_k=v_k'-\mathcal H v_k\), os integrandos são
\[
\rho_k=\frac{k^2}{4\pi^2a^4}
[|q_k|^2+(k^2+m^2a^2)|v_k|^2],
\]
\[
p_k=\frac{k^2}{4\pi^2a^4}
[|q_k|^2-(k^2/3+m^2a^2)|v_k|^2].
\]
A equação dos modos implica \(q_k'=-\mathcal Hq_k-(k^2+m^2a^2)v_k\), de onde se demonstra a conservação por modo:
\[
\rho_k'+3\mathcal H(\rho_k+p_k)=0.
\]

Foi preparado um teste simbólico-numérico para \(a(\eta)=\eta^2\), \(m=1\), que integra soluções exatas e compara o defeito de conservação com os kernels WKB4 truncados. É importante não exigir conservação exata dos kernels truncados: eles não são soluções exatas dos modos. O teste reporta esse defeito em vez de ocultá-lo.

**Limite:** ainda não se calcula a integral renormalizada completa. É necessário expandir separadamente os kernels nas ordens 0, 2 e 4, controlar o infravermelho, usar regulador comum e verificar conservação após sua remoção. Não há resultado para o tensor energia-momento do setor nano-oscilante.


**Resultados CI final (49629882125):** identidade simbólica exatamente zero; defeito relativo de conservação dos modos exatos entre \(1.46\times10^{-6}\) e \(1.51\times10^{-6}\). O defeito dos kernels WKB brutos, normalizado pela escala exata não subtraída, caiu de \(4.29\times10^{-6}\) em \(k=8\) para \(2.08\times10^{-9}\) em \(k=32\). Trata-se de diagnóstico UV, não de prova de conservação dos contratermos: ainda falta reexpandir cada produto e separar ordens adiabáticas 0, 2 e 4. A primeira execução após alterar o diagnóstico falhou por nome de variável obsoleto; após a correção, a CI passou.
