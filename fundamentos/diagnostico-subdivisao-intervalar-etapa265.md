# Diagnóstico de subdivisão intervalar — Etapa 265

## Objetivo
Quantificar o efeito da subdivisão temporal e de amplitudes sobre os enclosures de cada entrada da Hessiana truncada, e calcular uma primeira cota espectral por discos de Gershgorin.

## Definições
Para cada entrada intervalar \(W_{ij}\), a largura é
\[
\operatorname{wid}(W_{ij})=\overline W_{ij}-\underline W_{ij}.
\]
A cota inferior de Gershgorin usada é
\[
L_G=\min_i\left(\underline W_{ii}
-\sum_{j\ne i}\max(|\underline W_{ij}|,|\overline W_{ij}|)\right).
\]
Se \(L_G>0\), a matriz simétrica correspondente é estritamente positiva definida. Se \(L_G\le0\), o teste é inconclusivo, não uma prova de instabilidade.

## Implementação
O verificador verificadores/etapa265_subdivisao_intervalar.py compara a largura máxima das entradas em uma célula temporal com a maior largura das subcélulas, testa a inclusão das caixas-filhas de amplitude na caixa-mãe e relata a cota de Gershgorin.

## Limites
A subdivisão temporal é testada separadamente da subdivisão de amplitudes; a etapa ainda não cobre automaticamente todo o domínio \([-3,3]\times[-r,r]^4\). A cota de Gershgorin é conservadora e pode falhar mesmo quando a matriz é positiva. No ensaio local em [-0.1,0.1] x [-1,1]^4, a largura máxima caiu de 0.1797041 (uma célula) para 0.0995043 (oito células), e a estimativa mínima de Gershgorin passou de 0.7998071 para 0.8409522. Esses números são diagnósticos exploratórios: a extração dos extremos para `mp.mpf` padrão não preserva, por si só, arredondamento dirigido nas operações finais. Assim, não constituem certificado de positividade nem prova de estabilidade local. A próxima etapa deverá refazer as cotas com aritmética intervalar ponta a ponta ou racionais exatos.
