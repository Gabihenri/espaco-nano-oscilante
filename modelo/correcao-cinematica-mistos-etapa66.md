# Etapa 66 — correção cinemática dos canais mistos

## Achado crítico

A auditoria dos estados externos das etapas 63–65 revelou uma falha de cinemática: nos canais TL e LT, foram atribuídos módulos de momento diferentes às duas partículas do mesmo estado de centro de massa. Isso viola a conservação do momento espacial. O gerador de vértices e o somador de diagramas não verificavam automaticamente a conservação total das quatro pernas; portanto, uma expressão algébrica podia ser produzida para uma configuração que não representa um processo físico 2→2.

Os resultados mistos das etapas 63, 64 e 65 ficam invalidados. A expressão puramente tensorial TT antissimétrica da etapa 63 não é afetada.

## Cinemática correta

No referencial de centro de massa, para cada estado de duas partículas:
\[
\mathbf p_1=-\mathbf p_2,\qquad |\mathbf p_1|=|\mathbf p_2|=p.
\]
As energias podem diferir porque as velocidades dos modos diferem:
\[
E_T=c_Tp,\qquad E_L=c_Lp.
\]

Para TT→TL, tomando o módulo inicial k:
\[
2c_Tk=(c_T+c_L)r,\qquad r/k=2c_T/(c_T+c_L).
\]
Com c_T²=43/45 e c_L²=13/15:
\[
r/k=2\sqrt{215}/(\sqrt{215}+\sqrt{195}).
\]

Para LL→TL:
\[
2c_Lk=(c_T+c_L)r,\qquad r/k=2c_L/(c_T+c_L)
=2\sqrt{195}/(\sqrt{215}+\sqrt{195}).
\]

Em espalhamento elástico TL→TL, o módulo comum dos momentos inicial e final é o mesmo. A razão p/k=c_T/c_L, usada anteriormente, só pode aparecer em TT↔LL, não para definir os dois momentos de um estado TL.

## Recálculos simbólicos

O novo verificador reutiliza o gerador da etapa 54 e monta contato mais trocas s,t,u. Testa explicitamente, para cada processo, soma dos momentos espaciais igual a zero e soma das energias assinadas igual a zero.

Foram recalculados:
- TT_zz→TL_t, com r/k=2c_T/(c_T+c_L);
- TL_z→TL_z, com módulo comum;
- TL_z→LT_t, com módulo comum;
- LL→TL_t, com r/k=2c_L/(c_T+c_L).

Para TT→TL, a amplitude reversa, com momentos físicos invertidos e polarizações transportadas, coincide exatamente com a direta. A troca dos dois tensorais iniciais também deixa a amplitude inalterada. As expressões exatas são impressas pelo script.

## Estado da pesquisa

Esta etapa corrige a cinemática e invalida explicitamente os resultados mistos anteriores; não completa a matriz 9×9. As expressões mistas antigas não devem ser usadas em transformação helicoidal, ondas parciais ou unitariedade. Os novos resultados são apenas os canais listados acima e ainda precisam de auditoria sistemática de todas as polarizações e relações de Bose.

## Artefatos

- verificadores/verificar_kinematica_mistos_etapa66.py
- modelo/correcao-cinematica-mistos-etapa66.md
- diario_de_pesquisa/2026-12-15-etapa-66.md
