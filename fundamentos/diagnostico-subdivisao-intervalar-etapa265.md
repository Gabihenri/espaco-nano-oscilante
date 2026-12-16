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
A subdivisão temporal é testada separadamente da subdivisão de amplitudes; a etapa ainda não cobre automaticamente todo o domínio \([-3,3]\times[-r,r]^4\). A cota de Gershgorin é conservadora e pode falhar mesmo quando a matriz é positiva. Nenhuma conclusão de estabilidade global é antecipada.
