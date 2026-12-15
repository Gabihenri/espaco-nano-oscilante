# Corrigendum à Etapa 111 — distinção entre coeficiente angular e resíduo

A Etapa 111 registrou C[-1]=lim eps M_t e o descreveu em alguns trechos como “resíduo Laurentiano”. O termo é correto apenas no sentido de coeficiente da potência eps^(-1) na expansão em eps. **Não é o resíduo físico do polo do propagador longitudinal.**

O denominador satisfaz D_L=-a²r eps²+O(eps⁴). Portanto, se M_t=C[-1]/eps+O(1), então

lim(eps->0) D_L M_t=0.

O resíduo do canal deve ser definido por R_L=lim D_L M_t, com as convenções de propagador e normalização explicitadas. O valor C[-1] relatado anteriormente não prova a existência de um polo simples com resíduo não nulo.

Além disso, o histórico não contém log de execução do verificador que produziu o valor decimal. Até que o script seja executado e sua saída seja preservada, esse número deve ser tratado como **não certificado por execução reproduzível**.

Esta nota corrige a terminologia e o grau de confiança da Etapa 111; não apaga seu histórico nem altera a derivação exata do denominador.
