# Diário — média temporal e degenerescência de frequências

**Data:** 17/12/2026  
**Trilha:** C1, extensão dinâmica da correlação de fases.

## Pergunta

A média temporal elimina automaticamente os termos cruzados do tensor de gradientes?

## Derivação

No ponto espacial fixo, para \(\psi_a=\theta_a-\omega_at\), a covariância temporal exata é
\[
C_{ab}(T)=\frac12\cos(\Delta\theta-\Delta\omega t_c)
\operatorname{sinc}(\Delta\omega T/2)
-\frac12\cos(\Sigma\theta-\Sigma\omega t_c)
\operatorname{sinc}(\Sigma\omega T/2).
\]
Logo, os termos cruzados são suprimidos apenas quando a janela temporal resolve a diferença de frequências. Se \(\Delta\omega=0\), a interferência de diferença de fase persiste.

## Plano computacional

Comparar nove cenários com 24 modos, três espaçamentos espectrais e três durações de janela. A covariância fechada será confrontada com a quadratura temporal direta, antes de interpretar a anisotropia do tensor.

## Cuidados

- A média temporal em um ponto não é uma média espacial nem um ensemble.
- Degenerescência e quase degenerescência são propriedades do espectro, não da isotropia angular.
- A escala de batimento depende de \(|\Delta\omega|^{-1}\).
- O patch local/Minkowski não incorpora expansão FLRW nem backreaction.

## Estado

**DERIVADO:** fórmula de janela finita.  
**EM TESTE:** reprodução numérica e contraste degenerado/não degenerado.  
**EM ABERTO:** espectro e dinâmica do modelo cosmológico.


## Auditoria da CI — execução 49773096888

Job `153336596210`: **completed / success** (execução observada em 16/12/2026). Todos os passos, inclusive o verificador, concluíram com sucesso.

| Espaçamento \(\delta\) | Janela \(T\) | Anisotropia | Erro da covariância |
|---:|---:|---:|---:|
| 0 | 10 | 0.548312175 | 0.000000% |
| 0 | 50 | 0.545917198 | 0.000000% |
| 0 | 250 | 0.545873572 | 0.000004% |
| 0.01 | 10 | 0.603059881 | 0.000000% |
| 0.01 | 50 | 0.442877306 | 0.000001% |
| 0.01 | 250 | 0.344342594 | 0.000008% |
| 0.2 | 10 | 0.407186806 | 0.000001% |
| 0.2 | 50 | 0.218941434 | 0.000007% |
| 0.2 | 250 | 0.213706155 | 0.000032% |

Os erros relativos do tensor foram ainda menores: no máximo 0.000006%. Na janela longa \(T=250\), a norma dos termos fora da diagonal foi 8.210743610 no espectro degenerado e 0.036541432 no espectro separado.

**Conclusão:** a quadratura temporal reproduziu a fórmula fechada com precisão elevada. Na configuração testada, a degenerescência preservou termos cruzados mesmo na janela longa; o espaçamento espectral os suprimiu fortemente. A anisotropia não é função apenas da duração da janela: depende também do espectro, das fases iniciais, dos pesos e das direções.

**Limite:** esta CI valida uma identidade de média temporal em um ponto espacial e um conjunto finito de modos. Não demonstra degenerescência, ressonância ou persistência de anisotropia no modelo cosmológico.
