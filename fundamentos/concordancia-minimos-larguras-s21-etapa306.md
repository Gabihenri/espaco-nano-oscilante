# Concordância dos mínimos e larguras adaptativas — Etapa 306

## 1. Pergunta de auditoria
A instrumentação da árvore adaptativa da Etapa 305 reconstrói corretamente o menor limite inferior certificado pela rotina-base? A resposta é testada por macrocélula, e não apenas por uma comparação agregada.

## 2. Definição operacional
Seja \(L(C)\) o conjunto dos limites inferiores das componentes certificadas nas folhas de uma macrocélula \(C\). A rotina-base retorna
\[
m_{\mathrm{base}}(C)=\min L(C).
\]
A instrumentação registra, para cada folha \(F\), o menor limite inferior entre suas componentes, \(\ell(F)\), e reconstrói
\[
m_{\mathrm{trace}}(C)=\min_{F\text{ folha de }C}\ell(F).
\]
Como o mínimo sobre folhas e componentes é associativo,
\[
m_{\mathrm{trace}}(C)=\min_{F}\min_{j} L_j(F)=\min_{F,j}L_j(F).
\]
Portanto, a igualdade esperada com o campo `minimum` da rotina-base é uma identidade de agregação, desde que ambos os caminhos usem as mesmas folhas, limites e aritmética intervalar. O verificador exige igualdade dos objetos Arb, por macrocélula.

## 3. Procedimento
- Importa a rotina-base da Etapa 283 sem modificá-la.
- Fixa s=21, fases 0–4, 16 macrocélulas por fase e profundidade 10.
- Reexecuta a cobertura-base e a recursão instrumentada.
- Compara cobertura, folhas, inconclusivas, chamadas e mínimo por macrocélula.
- Agrega mínimos por fase e registra larguras temporais e das quatro amplitudes.
- Executa seis testes automatizados.

## 4. Resultado observado
A CI 49748211489 concluiu com sucesso. Os seis testes passaram. Nas cinco fases:
- 80/80 macrocélulas completas;
- 9.270 folhas certificadas;
- zero inconclusivas;
- 55.220 chamadas ao certificador;
- 7.566 folhas terminadas antes do limite e 1.704 no nível 10;
- concordância exata dos mínimos por macrocélula.

Os mínimos agregados por fase foram:
- Fases 0 e 4: \(1.2595786837723774\times10^{-5}\), aproximadamente;
- Fases 1, 2 e 3: \(1.3320353786035632\times10^{-3}\), aproximadamente.

Larguras observadas:
- tempo: \([1/64,1/8]\);
- amplitude 1: mínimo \(21/8\), máximo 42;
- amplitude 2: mínimo 21, máximo 42;
- amplitude 3: mínimo \(21/8\), máximo 42;
- amplitude 4: mínimo e máximo 42.

A amplitude 4 não foi subdividida nesta execução. Isso é uma observação sobre a política adaptativa e a configuração testada, não um teorema de dispensabilidade.

## 5. Interpretação
A comparação fecha a lacuna de consistência interna identificada na Etapa 305: o mínimo agregado das folhas rastreadas coincide com o mínimo retornado pela rotina-base em cada macrocélula. O resultado dá suporte à fidelidade do rastreamento e à agregação dos certificados nessa execução.

Não constitui verificação independente do algoritmo de certificação, pois a rotina instrumentada reutiliza o mesmo certificador intervalar e a mesma regra de divisão da rotina-base. A identidade algébrica dos mínimos não substitui auditoria independente dos limites produzidos.

## 6. Limites explícitos
Este experimento não prova positividade da Hessiana completa em todo o domínio, estabilidade física global, convergência uniforme, controle em tempo contínuo, validade cosmológica, nem equivalência entre ADM completa e ação cúbica. Não altera a situação da Etapa 178 (pendente sem aprovação integral) nem desbloqueia a Etapa 179.

## 7. Reprodutibilidade
- Verificador: `verificadores/etapa306_minimo_e_larguras_s21.py`
- Workflow: `.github/workflows/etapa306.yml`
- CI: [49748211489](https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49748211489)
