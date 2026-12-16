# Enclosure intervalar da Hessiana truncada — Etapa 264

## Objetivo
Acoplar as caixas intervalares do fundo FLRW da Etapa 262 à expressão simbólica da Hessiana \(W_{\mathrm{trunc}}\) usada nas Etapas 254–260, sem substituir previamente as grandezas por números de ponto flutuante.

## Construção
Para cada célula temporal \([t_0,t_1]\) e caixa independente dos multiplicadores \((x,y,z,h)\), a implementação:
1. obtém intervalos para \(a,H,\dot\phi,V,V_\phi,V_{\phi\phi},V_{\phi\phi\phi}\);
2. propaga esses intervalos pela matriz escalar \(W_{\mathrm{scalar}}\);
3. propaga os coeficientes geométricos e o bloco \(W_{hQQ}\);
4. combina os blocos com o termo livre e o fator de sobreposição \(1/\sqrt2\).

A avaliação de expressões algébricas é feita por mpmath.iv, com 40 dígitos. A inclusão das operações é válida para as expressões fornecidas, sujeita à auditoria independente das garantias de arredondamento da biblioteca e da cadeia de avaliação.

## Testes e alcance
Os testes verificam a inclusão da matriz de referência \(I\) quando amplitudes e tempo são zero, inclusão dessa referência numa célula temporal que a contém, ordenação/finitude das entradas e rejeição de caixas malformadas.

Esses testes validam a execução e casos de inclusão conhecidos; não provam positividade da matriz em uma caixa geral. O uso de intervalos naturais pode produzir sobre-estimativa severa por dependências repetidas. Nenhum limite inferior espectral uniforme é reivindicado nesta etapa. Duas falhas iniciais de CI identificaram a necessidade de encaminhar as constantes geradas por lambdify para o contexto intervalar e aplicar a congruência diagonal de normalização da Etapa 260; ambas foram corrigidas antes da execução aprovada.

## Próximo passo
Medir a largura das entradas por subdivisão temporal e de amplitudes; depois aplicar uma prova espectral por congruência intervalar, LDL com pivôs certificados ou uma cota perturbativa rigorosa em torno de uma matriz central.
