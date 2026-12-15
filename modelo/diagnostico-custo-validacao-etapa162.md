# Etapa 162 — diagnóstico do custo da validação integrada

## Estado inicial

HEAD confirmado antes desta etapa: `52605035c9d9a2f700528177791827d165193945`.

A execução GitHub Actions `49580215152`, no commit `4afe398825df1c460da3c12e417634b547186d74`, continua reportada como `in_progress`. Os passos de checkout, configuração do Python e instalação de SymPy/mpmath concluíram; o passo de execução do verificador não apresenta conclusão.

## Auditoria do caminho numérico

A rotina `compare_numeric` do verificador da Etapa 159 solicita derivadas de ordens 4, 6 e 8 de `numeric.F`. Por sua vez, cada avaliação de `numeric.F(z)` calcula a derivada angular de (V_L) por uma nova chamada a `mp.diff`:

[
F(z)=operatorname{mp.diff}_{\theta}(V_L(z,\theta),0)V_R(z,0).
]

Portanto, a extração de Taylor em (z) envolve diferenciação numérica externa de uma função que já contém diferenciação numérica interna. Esse aninhamento pode elevar significativamente o custo e torna o estágio pouco transparente quando o workflow não publica saída intermediária.

Há ainda outro fator de custo: antes da comparação numérica, o script percorre todos os coeficientes dos objetos Dual/PJet e aplica `sqrtdenest` e `simplify` individualmente. Expressões algébricas com radicais aninhados podem ter custo de simplificação muito desigual.

## Diagnóstico

- **Confirmado pelo código:** existe diferenciação numérica aninhada na validação (c_4,c_6,c_8).
- **Confirmado pelo estado do Actions:** o passo integrado permanece sem conclusão no momento da auditoria.
- **Não demonstrado:** que o aninhamento seja a causa exclusiva da demora; o processo não expôs traceback ou saída incremental.
- **Não certificado:** igualdade escalar/matricial completa e coeficientes de Taylor.

## Decisão metodológica

A próxima revisão deve remover a derivação angular numérica aninhada. A derivada angular será obtida por propagação de duais/derivação analítica no avaliador numérico, e a diferenciação em (z) será executada separadamente. Também serão separados os testes: identidade algébrica escalar/matricial, paridade e confronto independente de Taylor.

Não alterei a definição física nem os coeficientes-alvo nesta etapa. A alteração proposta é exclusivamente de arquitetura do verificador.
