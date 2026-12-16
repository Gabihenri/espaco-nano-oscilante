# Cobertura temporal intervalar — Etapa 267

## Objetivo
Investigar se o certificado local da Etapa 266 pode ser estendido por união de células temporais, mantendo amplitudes independentes em \([-1,1]^4\).

## Método
Particionar \([-1,1]\) em 1, 2, 4, 8 e 16 células. Em cada célula, construir a Hessiana intervalar com o fundo FLRW da Etapa 262 e calcular as cotas de Gershgorin da Etapa 266. A união das células cobre o intervalo temporal inteiro se todas as células forem fechadas e adjacentes.

## Critério
Uma partição só certifica positividade em \([-1,1]\times[-1,1]^4\) se cada célula tiver todos os limites inferiores de Gershgorin estritamente positivos. Uma célula inconclusiva impede a conclusão global para essa partição; não implica instabilidade.

## Reprodutibilidade
O workflow fixa mpmath 1.3.0, evitando mudança silenciosa da versão usada no cálculo intervalar. A documentação oficial alerta que o suporte intervalar de mpmath ainda é experimental; a conclusão continua condicionada à correção das funções intervalares utilizadas.

## Limites
O resultado, se positivo, refere-se somente à Hessiana truncada, ao intervalo temporal e à caixa de amplitudes indicados. Não é estabilidade dinâmica completa nem uma afirmação sobre amplitudes fora do cubo.
