# Diário — varredura adaptativa das bandas secundárias amortecidas

**Data:** 17/12/2026  
**Trilha:** C1 — Floquet amortecido.

## Motivação

O mapa discreto anterior encontrou apenas quatro brackets em quinze pares de amortecimento e ordem. A bisseção refinou esses quatro casos, mas não esclareceu se as combinações restantes eram estáveis ou apenas não resolvidas pela grade inicial.

## Experimento criado

Foi adicionado `verificadores/C1_varredura_adaptativa_bandas_secundarias.py` e seu workflow de CI. O protocolo examina ordens 3 e 4 para cinco amortecimentos, amplitudes de 0.10 a 0.80 em passos de 0.05, 3201 frequências por janela e 1024 subpassos por período.

A rotina imprime primeira detecção, transições na grade e casos sem detecção até o teto testado. O critério é \(\max_\Omega\mu_q>10^{-6}\), e o determinante da monodromia transformada deve permanecer unitário dentro de \(5\times10^{-10}\).

## Estado

**Aguardando execução e auditoria dos logs.** Nenhum resultado de banda é homologado nesta entrada.

## Ressalvas

A varredura não cobre ordens diferentes de 3 e 4, nem prova a ausência de bandas fora das janelas. Uma primeira detecção em uma amplitude da grade não é limiar contínuo. A aprovação da CI valida a execução e as verificações implementadas, não uma conclusão física cosmológica.

## Próximos passos

1. Auditar o log completo e extrair todas as primeiras detecções e transições.
2. Repetir os casos detectados com janelas ampliadas e resoluções temporais/espectrais independentes.
3. Refinar apenas brackets que permaneçam estáveis sob essas verificações.
4. Preservar a distinção entre o toy model e a hipótese física do projeto.
