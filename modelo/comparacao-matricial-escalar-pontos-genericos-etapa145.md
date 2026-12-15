# Etapa 145 — comparação independente em pontos genéricos

## Objetivo

Verificar a contração matricial da Etapa 143 corrigida contra a forma escalar de contração, em pontos \(z>0\) fora do limite \(z\to0\). A comparação usa a derivada angular calculada por diferenciação numérica de alta precisão em cada representação.

## Método

Para \(t=-1-z^2\), foram testados \(z=0.015,0.04,0.09,0.17\), com 70 dígitos de precisão. Em cada ponto:
1. reconstruíram-se \(p,q,s,r,q_i\), as normas e as três polarizações;
2. avaliou-se o vértice por matrizes \(3\times3\) e traços;
3. avaliou-se a mesma contração por produtos escalares;
4. compararam-se os valores no ponto e as derivadas em \(\theta=0\), usando \`mp.diff\`;
5. verificaram-se fechamento do momento, fechamento da energia e norma unitária das polarizações.

A forma escalar usada na comparação é a expansão algébrica da contração dos mesmos traços:
\[
2\operatorname{tr}(A_i)\operatorname{tr}(D_{jk})
+2t\operatorname{tr}(A_iD_{jk})
=
8iC_{jk}(k_i\cdot e_i)(e_j\cdot e_k)
+2itC_{jk}\,\mathcal F,
\]
onde
\[
\mathcal F=(e_i\cdot e_j)(e_k\cdot k_i)
+(k_i\cdot e_j)(e_k\cdot e_i)
+(e_i\cdot e_k)(e_j\cdot k_i)
+(k_i\cdot e_k)(e_j\cdot e_i).
\]

## Resultados

| \(z\) | \(\|r\|\) | \(\|q-s\|\) | \(\partial_\theta V_L(0)\) |
|---:|---:|---:|---:|
| 0.015 | 0.838494673425944043 | 0.161852300999686731 | \(0.00299725346287351428827673i\) |
| 0.04 | 0.839381635906762338 | 0.163081312264634430 | \(0.0211185291389677176002597i\) |
| 0.09 | 0.843532059428077920 | 0.168832307794112444 | \(0.102468439670330379153570i\) |
| 0.17 | 0.856366926842098635 | 0.186616821769707682 | \(0.322433989601264449525806i\) |

Em todos os quatro pontos, a diferença entre as derivadas matricial e escalar foi exatamente zero na aritmética de 70 dígitos. Os valores do vértice em \(\theta=0\) ficaram abaixo de \(10^{-55}\). Os resíduos de momento, energia e normalização ficaram abaixo de \(10^{-60}\).

## Classificação e limites

- **Verificado numericamente:** equivalência da contração matricial e escalar e de suas derivadas angulares nos quatro pontos indicados.
- **Verificado numericamente:** fechamento cinemático e normalização das polarizações nesses pontos.
- **Não demonstrado nesta etapa:** identidade simbólica para todo \(z\) e \(\theta\).
- **Não concluído nesta etapa:** comparação coeficiente a coeficiente entre a série truncada da Etapa 143 e o avaliador de referência; tampouco foi feita uma execução de ordem de truncagem superior. O teste atual verifica a fórmula matricial em pontos genéricos, não substitui essas duas verificações.

## Próxima etapa

Implementar comparação direta entre o vetor de coeficientes da série dual e a derivada numérica de referência para uma sequência de \(z\), e repetir o cálculo com \(N=5\) ou \(N=6\), registrando o erro de truncagem.
