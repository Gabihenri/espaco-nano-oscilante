# Robustez do certificado intervalar Arb — Etapa 269

## Pergunta
A positividade certificada na Etapa 268 persiste quando se alteram a precisão Arb, a subdivisão temporal e o tamanho do cubo de amplitudes?

## Método
Backend Arb/python-flint 0.9.0; precisão decimal configurada em 40, 60, 70 e 100 dígitos. Partições uniformes de \([-1,1]\) com 16, 32 e 64 células fechadas adjacentes. Cubos de amplitudes \([-s,s]^4\), com \(s=1/4,1/2,3/4,1,5/4,2,4\). A Hessiana e as funções de certificação são as mesmas da Etapa 268.

Uma célula só é certificada se as quatro cotas inferiores intervalares de Gershgorin forem estritamente positivas.

## Resultado da CI
[Execução 49698877627](https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49698877627): concluída com sucesso, **7 testes aprovados**.

### Precisão (16 células, amplitudes \([-1,1]^4\))
| Dígitos | Células inconclusivas | Menor limite inferior |
|---:|---:|---:|
| 40 | 0 | 0.300879786519 |
| 60 | 0 | 0.300879786461 |
| 70 | 0 | 0.300879786519 |
| 100 | 0 | 0.300879786461 |

A variação observada é da ordem de \(6\times10^{-11}\). As diferenças residuais são compatíveis com os limites externos produzidos pelas precisões/configurações examinadas; não se afirma monotonicidade do limite com a precisão.

### Subdivisão temporal (70 dígitos, amplitudes \([-1,1]^4\))
| Células | Células inconclusivas | Menor limite inferior |
|---:|---:|---:|
| 16 | 0 | 0.300879786519 |
| 32 | 0 | 0.303821892620 |
| 64 | 0 | 0.304871634791 |

O aumento de células melhora o menor limite inferior obtido neste conjunto de partições. Isso é um resultado observado, não um teorema de monotonicidade para qualquer subdivisão.

### Sensibilidade ao cubo de amplitudes (16 células, 70 dígitos)
| Escala \(s\) | Domínio | Células inconclusivas | Menor limite inferior |
|---:|---|---:|---:|
| 0.25 | \([-0.25,0.25]^4\) | 0 | 0.309075228320 |
| 0.50 | \([-0.50,0.50]^4\) | 0 | 0.306343414386 |
| 0.75 | \([-0.75,0.75]^4\) | 0 | 0.303611600472 |
| 1 | \([-1,1]^4\) | 0 | 0.300879786519 |
| 1.25 | \([-1.25,1.25]^4\) | 0 | 0.298147972652 |
| 2 | \([-2,2]^4\) | 0 | 0.289952530784 |
| 4 | \([-4,4]^4\) | 0 | 0.268098019315 |

Logo, nesta implementação, a positividade da Hessiana truncada foi certificada em todo o domínio conjunto
\[
t\in[-1,1],\qquad (x,y,z,h)\in[-4,4]^4,
\]
com a partição temporal de 16 células e as hipóteses intervalares declaradas. A margem diminui quando a caixa de amplitudes aumenta.

## Histórico de correção do teste
Duas execuções intermediárias falharam porque os testes presumiam incorretamente que as caixas \(s=5/4\) e \(s=2\) seriam inconclusivas. Os logs mostraram que ambas permaneciam certificadas. A expectativa foi corrigida; a caixa \(s=4\) também passou. As falhas foram erros nas hipóteses dos testes, não evidência de falha do certificado.

## Limites
- O resultado refere-se exclusivamente à Hessiana truncada codificada na Etapa 254.
- O domínio temporal permanece \([-1,1]\); não há extensão temporal adicional.
- A caixa de amplitudes testada termina em \(s=4\); não se afirma validade para amplitudes arbitrárias.
- A independência é do motor intervalar, não da derivação simbólica comum.
- Certificado positivo da Hessiana truncada não equivale a estabilidade dinâmica completa nem valida a truncagem como descrição física completa.
- Célula inconclusiva significaria apenas que o critério não certificou positividade; não provaria instabilidade.
