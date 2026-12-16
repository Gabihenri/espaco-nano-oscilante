# Robustez do certificado intervalar Arb — Etapa 269

## Pergunta
A positividade certificada na Etapa 268 persiste quando se alteram a precisão Arb, a subdivisão temporal e o tamanho do cubo de amplitudes?

## Desenho
- Precisões decimais: 40, 60, 70 e 100 dígitos.
- Partições uniformes de \([-1,1]\): 16, 32 e 64 células fechadas adjacentes.
- Cubos de amplitudes: \([-s,s]^4\), com \(s=1/4,1/2,3/4,1\).
- Controle de estresse: \(s=5/4\), sem pressupor que a certificação persista.
- Backend: Arb/python-flint 0.9.0; as fórmulas são herdadas do verificador da Etapa 268.

## Interpretação pré-definida
Uma célula é certificada somente se as quatro cotas inferiores intervalares de Gershgorin forem estritamente positivas. Célula sem certificado é inconclusiva, não prova de autovalor negativo. O valor mínimo reportado é o menor limite inferior positivo encontrado, não um autovalor.

## Limites
A variação de precisão não torna independente a derivação simbólica. As partições cobrem apenas \([-1,1]\), e os cubos de amplitudes indicados. O controle \(s=5/4\) serve para localizar perda de poder do critério, não para inferir instabilidade. Resultado computacional condicionado à correta tradução do modelo simbólico e às garantias de Arb/FLINT.
