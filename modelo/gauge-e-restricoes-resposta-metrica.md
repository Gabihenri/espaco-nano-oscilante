# Gauge e restrições na resposta métrica à modulação

## 1. Métrica escalar

Para cada setor de Fourier longitudinal, pode-se usar o gauge Newtoniano:
\[
ds^2=-(1+2\Psi)dt^2+
a^2(t)(1-2\Phi)\delta_{ij}dx^idx^j,
\]
quando a decomposição vetorial/tensorial da fonte é nula. Em presença de tensão anisotrópica, \(\Phi\) e \(\Psi\) não podem ser identificados a priori.

As equações escalares de Einstein contêm:
- uma restrição de energia, proveniente de \(00\);
- uma restrição de momento, proveniente de \(0i\);
- a equação espacial de traço;
- a equação espacial sem traço, que relaciona a diferença das potenciais à tensão anisotrópica.

Os sinais e fatores dependem da convenção de Fourier e da definição do potencial de velocidade. A implementação deve derivá-los da mesma convenção adotada para \(h_{\mu\nu}\), não copiar equações de fontes com assinaturas diferentes.

## 2. Cuidado de gauge dos campos

Como \(\bar\chi^I=qx^I\), perturbações dos campos transformam sob difeomorfismos espaciais. Para \(q\ne0\), pode-se escolher gauge de coordenadas dos campos, \(\delta\chi^I=0\), localmente onde o jacobiano \(\partial_i\bar\chi^I=q\delta_i^I\) é invertível. Nesse gauge, a informação física da modulação é transferida para a métrica e para a geometria das hipersuperfícies.

Outra opção é manter os campos perturbados e construir combinações gauge-invariantes. Não se deve impor simultaneamente \(\delta\chi^I=0\) e condições espaciais que já gastem os mesmos graus de liberdade.

## 3. Vínculos

As componentes \(00\) e \(0i\) não são equações de evolução independentes. Elas restringem dados iniciais. Uma solução numérica deve:
1. resolver os vínculos em cada modo;
2. evoluir as variáveis dinâmicas;
3. monitorar o resíduo dos vínculos;
4. verificar convergência com resolução e precisão;
5. confirmar que os modos puramente gauge não são interpretados como instabilidades.

## 4. Situação atual

A fonte de matéria foi projetada em setores de Fourier e identificada como escalar modo a modo. A resposta métrica ainda não foi integrada. O próximo passo computacional é montar o sistema linear por modo \(K=k\) em uma convenção fixa e verificar a consistência das restrições antes de estender à soma dos três eixos.
