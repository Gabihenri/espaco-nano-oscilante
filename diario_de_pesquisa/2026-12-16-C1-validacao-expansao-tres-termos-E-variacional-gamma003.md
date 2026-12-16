# Validação da expansão de três termos com E variacional — C1 (γ = 0,03)

**Data:** 16/12/2026  
**Estado:** CI 49839817398 aprovada; 48 raízes verificadas em três configurações DOP853.

## Objetivo

Substituir a estimativa empírica de E pelo coeficiente obtido por sensibilidades variacionais de quarta ordem e testar diretamente
\[
\Omega_\pm(\delta)=\Omega_c\pm C\delta^{1/2}+D\delta\pm E\delta^{3/2}.
\]
As raízes de referência são calculadas diretamente pela condição de traço amortecida
\[
F(\varepsilon,\Omega)=\operatorname{tr}M+1+e^{-4\pi\gamma/\Omega}=0,
\quad \varepsilon=\varepsilon_c+\delta.
\]

## Protocolo

O verificador `verificadores/C1_validacao_expansao_tres_termos_E_variacional_gamma003.py` avalia oito valores de δ (10⁻⁵, 2×10⁻⁵, 3×10⁻⁵, 5×10⁻⁵, 5,75×10⁻⁵, 6×10⁻⁵, 7,5×10⁻⁵ e 10⁻⁴), dois ramos e três configurações DOP853: 48 raízes. Compara aproximações de um, dois e três termos, verifica o resíduo de F, Liouville e a deriva das raízes entre configurações.

CI: execução `49839817398`, job `153570113289`, conclusão success. Commit testado: `04090a78b31139d552bfc0ecdecfa859e9a81a15`.

## Resultados

- Coeficientes usados: εc = 0,712075729483376; Ωc = 0,638124856774670; C = 0,05725133012512; D = −0,08995695476375; E variacional = 0,09524954217961.
- 48 raízes diretas calculadas (8 δ × 2 ramos × 3 configurações).
- Maior erro relativo da expansão de três termos, normalizado pela semilargura C√δ: 1,456498×10⁻⁶.
- Maior erro absoluto da expansão de três termos: 8,338643×10⁻¹⁰.
- Maior erro absoluto da expansão de dois termos: 9,608341×10⁻⁸.
- Maior erro absoluto da aproximação de um termo: 9,091779×10⁻⁶.
- Ganho entre os máximos de erro absoluto das expansões de dois e três termos: 115,2267.
- Deriva máxima das raízes entre configurações: 6,850076×10⁻¹⁴.
- Erro máximo de Liouville: 4,551914×10⁻¹⁵.
- Resíduos de F nas raízes: magnitude máxima inferior a 10⁻¹⁵ nos registros impressos.

A correção variacional de ordem δ^(3/2) reduz o erro máximo absoluto em mais de duas ordens de grandeza em relação à aproximação de dois termos, na faixa amostrada. A estabilidade entre configurações é muito superior à escala dos erros de aproximação.

## Interpretação e limites

A expansão de três termos com E variacional está numericamente validada para os oito valores de δ e os dois ramos testados, até δ = 10⁻⁴, sob o critério adotado. Isto não prova raio matemático de convergência, não exclui comportamento diferente fora da faixa amostrada e não certifica completude global da fronteira C1. A conclusão é restrita ao oscilador amortecido com γ = 0,03 e à condição de traço utilizada. Não implica compatibilidade cosmológica FLRW nem resolve a equivalência ADM completa versus ação cúbica.
