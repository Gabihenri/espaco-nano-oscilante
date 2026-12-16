# Diário — amplitude da banda de Floquet

**Data:** 17/12/2026  
**Trilha:** C1, continuação do teste paramétrico.

## Pergunta

Como a largura da primeira banda instável e o expoente de crescimento máximo dependem da amplitude \(\epsilon\) da modulação?

## Hipótese perturbativa

Para modulação fraca e \(\omega_0=1\), espera-se em primeira ordem:
\[
\Delta\Omega\propto\epsilon,
\qquad \mu_{\max}\approx\epsilon/4.
\]
A largura será operacionalmente definida pelo limiar numérico \(\mu>10^{-4}\).

## Protocolo

Quatro amplitudes (0.05, 0.10, 0.20, 0.30), varredura de 121 frequências de modulação entre 1.70 e 2.30 e 1024 subpassos por período. As bordas serão interpoladas entre pontos vizinhos da malha. Será verificado o determinante da monodromia e a estabilidade dos controles já coberta no teste Floquet anterior.

## Limites

O modelo continua sendo um oscilador linear periódico isolado. A modulação não foi deduzida do Espaço Nano-Oscilante; não há expansão FLRW, interação não linear ou backreaction.

## Estado

**EM TESTE:** tendência da largura e do pico com a amplitude.  
**EM ABERTO:** convergência de malha, correções não lineares e origem cosmológica da modulação.


## Auditoria da CI — execução 49773661205

Job `153338551211`: **completed / success**. Resultados observados:

| \(\epsilon\) | Borda inferior | Borda superior | Largura | \(\mu_{max}\) |
|---:|---:|---:|---:|---:|
| 0.05 | 1.970511 | 2.024933 | 0.054422 | 0.012499065 |
| 0.10 | 1.945182 | 2.049953 | 0.104770 | 0.024992642 |
| 0.20 | 1.895066 | 2.099963 | 0.204897 | 0.049941492 |
| 0.30 | 1.845037 | 2.149959 | 0.304922 | 0.074807037 |

Razões observadas:
- \(\Delta\Omega/\epsilon\): 1.088442, 1.047702, 1.024483, 1.016406.
- \(\mu_{max}/\epsilon\): 0.249981, 0.249926, 0.249707, 0.249357.

O determinante da monodromia desviou no máximo \(1.177\times10^{-14}\) de um. As quatro amplitudes passaram os critérios de crescimento monotônico e localização do pico.

**Conclusão:** no oscilador de teste, a largura da primeira banda é aproximadamente proporcional a \(\epsilon\), e o expoente máximo segue \(\mu_{max}\approx\epsilon/4\) no intervalo avaliado. A razão da largura se aproxima de 1 quando a amplitude diminui, consistente com a previsão de primeira ordem. O pequeno deslocamento do pico em \(\epsilon=0.30\) (\(\Omega=1.995\)) é compatível com a resolução da malha e possíveis correções de ordem superior.

**Limite:** bordas dependem do limiar operacional \(\mu>10^{-4}\), da discretização da frequência e do integrador. Não é uma previsão física do Espaço Nano-Oscilante.
