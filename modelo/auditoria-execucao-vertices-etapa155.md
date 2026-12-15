# Etapa 155 — auditoria de execução e simplificação algébrica

## Escopo

Auditar o verificador físico da Etapa 154, executar uma reprodução local das identidades cinemáticas e identificar bloqueios antes de certificar os coeficientes do produto de vértices.

## Confirmação do estado

A branch `main) estava em `9cb3b18fce57915ab84ed3bd2d58a7eca88a3afb` no início desta etapa. O verificador físico e as rotinas das Etapas 152–153, além do avaliador matricial original da Etapa 133, foram relidos.

## Resultado da auditoria algébrica

A reprodução local da álgebra truncada em (u=z^2) confirmou que os resíduos dos testes de normas de `r` e `s` são nulos em todos os coeficientes até (u^6). A simplificação padrão de SymPy, porém, não reconhece alguns zeros imediatamente: aparecem radicais aninhados equivalentes a expressões simples, por exemplo
\[
\sqrt{73-40\sqrt3}=4\sqrt3-5,
\qquad
\sqrt{803761-455200\sqrt3}=400\sqrt3-569.
\]
Após aplicar `sqrtdenest` antes de `simplify`, os sete coeficientes de cada resíduo tornam-se exatamente zero.

Isso revelou uma fragilidade real no auxiliar `zero_coeffs` da Etapa 154: a comparação direta com zero podia rejeitar identidades verdadeiras por insuficiência de simplificação. O auxiliar foi corrigido para usar `sp.sqrtdenest` antes de `sp.simplify`.

## Limite de execução

A tentativa de reproduzir a construção simbólica integral das polarizações e dos vértices excedeu o limite de execução disponível durante a expansão algébrica das divisões por normas. Portanto:

- **Confirmado por reprodução local:** identidades das normas \\(\\lVert r\\rVert=R_0\\) e \\(\\lVert s\\rVert=S_0\\) até (u^6), depois de denestagem algébrica.
- **Corrigido no repositório:** teste exato de zeros algébricos com radicais aninhados.
- **Não concluído:** execução integral do script 154, comparação coeficiente a coeficiente com o avaliador 133 e certificação de (c_4,c_6).
- **Não inferido:** a correção do teste de zeros não demonstra, por si só, que o cálculo completo está correto ou executável em tempo razoável.

## Auditoria estrutural

A leitura comparativa confirmou correspondência das convenções geométricas essenciais entre os dois avaliadores: (r=p+q-s), (q_i=q-s), polarizações transversais e a rotação angular de (s). A igualdade da expressão matricial completa ainda precisa ser verificada numericamente em pontos comuns.

## Próxima etapa

Reduzir o custo simbólico — preferencialmente avaliando os jatos em um corpo algébrico normalizado ou separando a validação numérica de alta precisão da extração simbólica — e então confrontar os valores com a Etapa 133. Não declarar (c_4,c_6) certificados até essa comparação.
