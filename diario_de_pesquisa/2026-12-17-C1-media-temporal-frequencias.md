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
