# 16/12/2026 — Derivação variacional do coeficiente H da dobra C1 (γ = 0,03)

## Pergunta
Determinar numericamente, por sensibilidades variacionais independentes da extração simbólica, o coeficiente H da expansão local das duas fronteiras antiperiódicas:
\[
x_\sigma=\Omega_\sigma-\Omega_c
=\sigma Cs+Ds^2+\sigma Es^3+Gs^4+\sigma Hs^5+O(s^6),\qquad s=\sqrt{\delta}.
\]

## Método
Integração da matriz fundamental e das sensibilidades mistas de
\[
X'=\frac1\Omega
\begin{pmatrix}0&1\\-(1+\varepsilon\cos\tau)&-2\gamma\end{pmatrix}X,
\quad 0\leq\tau\leq2\pi,
\]
com DOP853, em três configurações independentes de tolerância. As derivadas de F foram propagadas até ordens totais seis (i≤3 e j≤6), e C,D,E,G,H foram obtidos da condição F(εc+s², Ωc+xσ)=0. As raízes foram localizadas diretamente para seis valores de δ, dois ramos e três configurações: 36 comparações.

## Resultado homologado
CI GitHub Actions 49856680561, job 153630180024, conclusão success; commit testado 4b853213aaff2e660d5a6967d35a596649fad627.

\[
\boxed{H=0,06866250048427}
\]
Os três resultados independentes de H foram 0,06866250048426–0,06866250048427. Coeficientes de referência:
- εc = 0,71207572948338; Ωc = 0,638124856774670;
- C = 0,05725133012512;
- D = −0,08995695476375;
- E = 0,09524954217961;
- G = −0,08270241182835.

## Auditoria numérica dos logs
- deriva do ponto crítico entre configurações: 1,221245×10⁻¹⁴;
- deriva relativa máxima dos coeficientes: 6,139533×10⁻¹⁴;
- deriva máxima das raízes entre configurações: 3,541611×10⁻¹⁴;
- resíduo máximo de Liouville: 5,995204×10⁻¹⁵;
- resíduos |F| nas raízes diretas: ordem 10⁻¹⁵;
- 36 raízes, δ ∈ {10⁻⁴, 2×10⁻⁴, 3×10⁻⁴, 5×10⁻⁴, 7,5×10⁻⁴, 10⁻³}, ambos os ramos.

A expansão de quatro termos (até Gs⁴) apresentou erro relativo normalizado máximo 1,208524×10⁻⁶; com Hs⁵, o máximo foi 1,207288×10⁻⁸. O erro absoluto máximo caiu de 2,187968×10⁻⁹ para 2,185729×10⁻¹¹, ganho de aproximadamente 100,10 vezes.

## Interpretação e limites
A derivação variacional numérica confirma, em precisão de máquina e sob três configurações de integração, a fórmula simbólica de H homologada anteriormente. O termo de quinta ordem melhora a aproximação das raízes na faixa finita testada até δ=10⁻³.

Isto não constitui prova intervalar, não estabelece raio rigoroso de convergência nem garante completude/globalidade das fronteiras. A CI verifica o algoritmo e os critérios codificados; não substitui demonstração analítica da série.

## Próximo passo
Executar validação ampliada e mais densa da expansão de cinco termos, comparando raízes diretas, erros por ramo, escalas de integração e comportamento ao aproximar-se do limite operacional já estudado. Só depois avaliar se a faixa útil pode ser estendida.
