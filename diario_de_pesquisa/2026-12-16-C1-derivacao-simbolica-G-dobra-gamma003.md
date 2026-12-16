# Derivação simbólica do coeficiente G da dobra C1 — γ = 0,03

**Data:** 16/12/2026  
**CI simbólica:** 49845066493 — aprovada  
**Commit do verificador simbólico:** `159ff99ce07bf7b1f6529d8b992c979d8c78842c`

## Resultado formal

Para
\[
\Omega_\pm-\Omega_c=\pm C s+D s^2\pm E s^3+G s^4+O(s^5),
\qquad s=\sqrt{\delta},
\]
a extração do coeficiente de (s^5) em (F(\varepsilon_c+s^2,\Omega_c+x)=0) fornece
\[
G=-\frac{
F_{\Omega\Omega}DE
+\frac12F_{\Omega\Omega\Omega}(C^2E+CD^2)
+\frac16F_{\Omega^4}C^3D
+\frac1{120}F_{\Omega^5}C^5
+F_{\varepsilon\Omega}E
+F_{\varepsilon\Omega\Omega}CD
+\frac16F_{\varepsilon\Omega^3}C^3
+\frac12F_{\varepsilon^2\Omega}C
}{
F_{\Omega\Omega}C
}.
\]

A CI simbólica reconstruiu a expansão multivariável até ordem (s^5), verificou a identidade do coeficiente e confirmou que a solução para (G) é comum aos ramos \(\sigma=\pm1\). A derivação requer regularidade suficiente de (F), com derivadas de quinta ordem em \(\Omega\) e derivadas mistas \(F_{\varepsilon\Omega^3}\), \(F_{\varepsilon^2\Omega}\).

## Artefatos

- Derivação: [`C1-derivacao-coeficiente-G-dobra-gamma003.md`](../modelo/C1-derivacao-coeficiente-G-dobra-gamma003.md)
- Verificador simbólico: [`C1_derivacao_simbolica_G_dobra_gamma003.py`](../verificadores/C1_derivacao_simbolica_G_dobra_gamma003.py)
- Workflow: [`C1-derivacao-simbolica-G-dobra-gamma003.yml`](../.github/workflows/C1-derivacao-simbolica-G-dobra-gamma003.yml)

## Limites e continuação

A aprovação valida a identidade algébrica formal, não os valores numéricos das derivadas nem o coeficiente numérico (G). A próxima etapa calcula (G) por sensibilidades variacionais até ordem total cinco, com validação em configurações DOP853 e comparação com raízes diretas. Nenhum resultado numérico para (G) deve ser afirmado antes da CI correspondente.

O estudo continua restrito ao oscilador C1 amortecido com \(\gamma=0{,}03\). Este resultado não prova raio de convergência, completude global da fronteira, compatibilidade FLRW ou equivalência ADM completa versus ação cúbica.
