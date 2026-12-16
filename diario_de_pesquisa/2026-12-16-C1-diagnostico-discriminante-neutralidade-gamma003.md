# 2026-12-16 — diagnóstico ponto a ponto do discriminante e da neutralidade de Floquet C1

## Pergunta
Na janela local já usada para rastrear os dois multiplicadores, qual ramo controla o expoente líquido e onde a grade detecta cruzamentos neutros?

## Protocolo
- cinco amplitudes previamente auditadas;
- 81 frequências uniformes em [0,63808; 0,63817];
- integração da matriz de monodromia amortecida por DOP853;
- cálculo do discriminante, módulos dos dois multiplicadores e expoente dominante \(\mu=\log(\rho(M))/T\);
- detecção de brackets de mudança de sinal de \(\mu\);
- controle da identidade de Liouville.

## Execução e homologação
- Verificador: `verificadores/C1_diagnostico_discriminante_neutralidade_gamma003.py`.
- Workflow: `.github/workflows/C1-diagnostico-discriminante-neutralidade-gamma003.yml`.
- Correção de caso de borda na detecção de zeros exatos: commit `8601a55610af192de83ae16ab3344795cebb61a7`.
- CI: execução `49815406435`, concluída com sucesso no commit correto da `main`.

## Resultados
Cada linha abaixo contém dois brackets, primeiro a fronteira esquerda e depois a direita.

| \(\varepsilon\) | Bracket esquerdo | Bracket direito |
|---:|---:|---:|
| 0,7120757568125 | [0,638114875; 0,638116000] | [0,638134000; 0,638135125] |
| 0,7120757812250 | [0,638111500; 0,638112625] | [0,638137375; 0,638138500] |
| 0,7120758056375 | [0,638108125; 0,638109250] | [0,638139625; 0,638140750] |
| 0,7120758300500 | [0,638105875; 0,638107000] | [0,638143000; 0,638144125] |
| 0,7120758544625 | [0,638103625; 0,638104750] | [0,638144125; 0,638145250] |

Controles globais na malha:
- 10 brackets de mudança de sinal (duas por amplitude);
- discriminante entre \(1,989876845\times10^{-1}\) e \(1,990290475\times10^{-1}\);
- zero pontos classificados como complexos;
- expoente entre \(-7,649044506\times10^{-8}\) e \(1,607961221\times10^{-8}\);
- módulo mínimo do multiplicador subdominante próximo de \(5,538726641442\times10^{-1}\);
- erro máximo de Liouville: \(5,662\times10^{-15}\).

O módulo do multiplicador dominante atravessa 1 nos dez brackets. O subdominante permanece estritamente abaixo de 1 na amostra. O discriminante positivo indica dois multiplicadores reais em todos os pontos avaliados; esta saída, por si só, não registra o sinal individual dos autovalores.

## Interpretação
A grade sustenta uma faixa local de crescimento positivo delimitada por duas fronteiras neutras para cada amplitude. A fronteira esquerda desloca-se para frequências menores com o aumento da amplitude; a direita desloca-se para frequências maiores, coerente com a tendência de alargamento já observada no estudo de sensibilidade.

## Limitações
A detecção por mudança de sinal em grade finita não exclui tangências, raízes múltiplas, componentes estreitas não amostradas ou raízes fora da janela. Os brackets não são raízes refinadas. Não se conclui topologia global das regiões de estabilidade.

## Próximo passo
Refinar os dez brackets por bisseção e comparar duas configurações de tolerância temporal. A etapa seguinte também verificará o sinal do multiplicador dominante na neutralidade, sem antecipar que ele seja necessariamente \(-1\).
