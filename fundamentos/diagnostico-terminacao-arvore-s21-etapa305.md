# Fundamentação — diagnóstico de terminação da árvore adaptativa em s=21 (Etapa 305)

## 1. Árvore de certificação

Cada nó representa uma célula composta por um intervalo temporal e quatro intervalos de amplitude. O certificador intervalar tenta provar positividade dos limites de Gershgorin em toda a célula. Se certifica, o nó é uma folha terminal certificada. Se não certifica e a profundidade máxima ainda não foi alcançada, a célula é subdividida. Se não certifica no limite, é registrada como inconclusiva.

Na Etapa 305, o limite configurado foi 10. Uma folha certificada exatamente no nível 10 é terminal certificada, não inconclusiva. A distinção é essencial para interpretar corretamente a profundidade efetiva.

## 2. Regra de seleção reproduzida

Para fase (p), macrocélula (r) e profundidade (d), o conjunto de candidatos é
[
C(p,r,d)=\operatorname{sort}\{(p+r+d+j)\bmod 5:j=0,1,2\}.
]
A coordenada 0 divide o intervalo temporal; as coordenadas 1–4 dividem uma das quatro amplitudes.

Para cada candidato (c), sejam (B_{c,1}) e (B_{c,2}) os dois filhos e (g(B)) o menor limite inferior entre os limites intervalares certificados nessa caixa. O score utilizado é
[
S(c)=\min\{g(B_{c,1}),g(B_{c,2})\}.
]
Escolhe-se o candidato que maximiza (S(c)), com desempate pela menor coordenada. Essa é a regra presente em `etapa283_fase_ciclica.py`; a Etapa 305 a instrumenta, sem modificar o algoritmo.

## 3. Resultados

Para (s=21), cinco fases e 16 macrocélulas por fase:

- 80/80 macrocélulas completas;
- 9.270 folhas certificadas;
- zero folhas inconclusivas;
- 55.220 chamadas ao certificador;
- 7.566 folhas certificadas antes do nível 10;
- 1.704 folhas certificadas exatamente no nível 10.

As contagens por fase estão na tabela do diário da Etapa 305. A largura temporal das folhas observadas ficou entre (1/64) e (1/8).

## 4. O que os dados permitem afirmar

A árvore é adaptativa: folhas distintas terminam em profundidades distintas. A profundidade máxima 10 é atingida em algumas ramificações, mas não em todas. A fase cíclica altera a estrutura da árvore e os totais agregados.

O fato de não haver folhas inconclusivas significa que todas as macrocélulas testadas foram cobertas por folhas certificadas dentro do limite configurado. Isso é uma conclusão computacional sobre a instância, o modelo de intervalos, os parâmetros e a implementação utilizados.

## 5. O que permanece em aberto

O experimento não identifica causalmente se a terminação antecipada decorre principalmente da geometria das caixas ou da heurística de seleção de divisão. Para isso, será necessário comparar estratégias de divisão mantendo constantes as caixas iniciais, o certificador e os parâmetros.

A instrumentação registra os limites inferiores por folha, mas a asserção de concordância da Etapa 305 não confronta o mínimo agregado com o campo `minimum` da rotina-base. Essa verificação é uma pendência explícita para a Etapa 306.

Não se infere positividade da Hessiana completa, estabilidade física global, controle uniforme em tempo contínuo, validade cosmológica ou equivalência ADM completa–ação cúbica.
