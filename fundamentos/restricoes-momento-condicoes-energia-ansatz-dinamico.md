# Restrições de momento e condições de energia para a perturbação conforme dinâmica

**Data:** 15/12/2026  
**Natureza:** estudo de fundamentos; continuação do ansatz conforme espaço-temporal. Não é etapa numerada do pipeline da Etapa 178.  
**Convenções:** assinatura \((-+++ )\), \(c=1\), \(G_{\mu\nu}=8\pi G_N T_{\mu\nu}\), \(\phi=\varepsilon\cos(\omega t)\cos(kx)\), com \(\varepsilon>0\), \(\omega,k>0\). Para amplitude negativa, a mesma conclusão é obtida deslocando \(x\) em meio período.

## 1. Componentes necessárias

Para
\[
g_{\mu\nu}=e^{2\phi}\eta_{\mu\nu},
\]
a expressão exata é
\[
G_{\mu\nu}=-2\phi_{,\mu\nu}
+2\phi_{,\mu}\phi_{,\nu}
+\eta_{\mu\nu}\big[2\Box_\eta\phi+(\partial\phi)^2_\eta\big].
\]
Como \(\phi\) depende apenas de \(t,x\), as componentes independentes são
\[
\begin{aligned}
G_{00}&=3\phi_t^2-2\phi_{xx}-\phi_x^2,\\
G_{11}&=3\phi_x^2-2\phi_{tt}-\phi_t^2,\\
G_{01}&=-2\phi_{tx}+2\phi_t\phi_x,\\
G_{22}=G_{33}&=-2\phi_{tt}+2\phi_{xx}-\phi_t^2+\phi_x^2.
\end{aligned}
\]
Na tétrade ortonormal do observador normal à foliação, cada componente é multiplicada por \(e^{-2\phi}\). Assim, a densidade, o fluxo longitudinal e as pressões principais são
\[
\rho=\frac{e^{-2\phi}G_{00}}{8\pi G_N},\quad
q_x=\frac{e^{-2\phi}G_{01}}{8\pi G_N},\quad
p_x=\frac{e^{-2\phi}G_{11}}{8\pi G_N},\quad
p_\perp=\frac{e^{-2\phi}G_{22}}{8\pi G_N}.
\]
Há fluxo de energia em geral; portanto não se deve tratar a fonte como fluido perfeito comóvel sem justificativa.

## 2. Restrições de momento

Com
\[
K^j{}_i=-e^{-\phi}\phi_t\delta^j_i,\qquad
K=-3e^{-\phi}\phi_t,
\]
a combinação ADM é
\[
D_j(K^j{}_i-\delta^j_iK)
=2e^{-\phi}(\phi_{ti}-\phi_t\phi_i).
\]
Para \(i=x\), a projeção normal-espacial do tensor de Einstein dá
\[
-e^{-\phi}G_{0x}
=2e^{-\phi}(\phi_{tx}-\phi_t\phi_x),
\]
e as componentes \(i=y,z\) anulam-se. Portanto, as três restrições de momento são satisfeitas identicamente quando a fonte é definida por \(T_{\mu\nu}=G_{\mu\nu}/(8\pi G_N)\). Isso é uma consistência geométrica das restrições, não uma validação independente de uma teoria material.

## 3. Teste decisivo das condições de energia

Considere o evento
\[
t=0,\qquad x=\frac{\pi}{k}.
\]
Nesse ponto, para \(\varepsilon>0\),
\[
\phi=-\varepsilon,\quad
\phi_t=\phi_x=\phi_{tx}=0,\quad
\phi_{tt}=\varepsilon\omega^2,\quad
\phi_{xx}=\varepsilon k^2.
\]
Logo
\[
G_{00}=-2\varepsilon k^2,\qquad
G_{11}=-2\varepsilon\omega^2,\qquad
G_{01}=0.
\]
Na tétrade ortonormal:
\[
\rho=-\frac{2\varepsilon k^2e^{2\varepsilon}}{8\pi G_N}<0,
\qquad
\rho+p_x
=-\frac{2\varepsilon(k^2+\omega^2)e^{2\varepsilon}}{8\pi G_N}<0.
\]

Consequências:

- **NEC (condição de energia nula): violada.** Um vetor nulo longitudinal \(\ell^{\hat a}=(1,1,0,0)\) produz \(T_{\hat a\hat b}\ell^{\hat a}\ell^{\hat b}=\rho+p_x<0\).
- **WEC (condição de energia fraca): violada.** O observador normal mede \(\rho<0\).
- **DEC (condição de energia dominante): violada.** A DEC implica a WEC, que já falha.
- **SEC (condição de energia forte): violada.** A condição forte inclui \(\rho+p_x\geq0\), que falha no mesmo evento.

Para \(\varepsilon<0\), escolha \(t=0,x=0\); obtém-se o mesmo sinal negativo substituindo \(\varepsilon\) por \(|\varepsilon|\). Portanto, para qualquer amplitude não nula e frequências não nulas, o tensor-fonte de Einstein associado a este perfil viola as quatro condições listadas em pelo menos uma região.

## 4. Significado físico

O resultado é uma obstrução clara para interpretar este perfil periódico específico como fonte de matéria clássica que satisfaça as condições de energia usuais em todos os pontos. Não é um teorema contra toda perturbação conforme, todo modelo de espaço nano-oscilante ou toda teoria de gravidade modificada.

A violação também não pode ser corrigida simplesmente chamando o tensor-fonte de “energia efetiva”: se as equações de Einstein usuais forem mantidas, a fonte precisa ser especificada e sua interpretação física justificada. Uma teoria com campos não canônicos, acoplamentos não mínimos ou gravidade modificada exigiria ação e análise próprias; não deve ser introduzida ad hoc para contornar o resultado.

## 5. Estado das conclusões

- **Demonstrado algebricamente:** as componentes de \(G_{\mu\nu}\) e as restrições ADM para o ansatz.
- **Demonstrado por contraexemplo explícito:** NEC, WEC, DEC e SEC não são satisfeitas globalmente pelo tensor-fonte formal para amplitude não nula.
- **Não demonstrado:** inexistência de outros perfis dinâmicos admissíveis, estabilidade ou compatibilidade com FLRW.
- **Não inferível:** produção de energia escura ou aceleração cósmica.

## 6. Próxima direção de pesquisa

O próximo passo não deve ser ajustar parâmetros deste perfil para esconder a violação pontual. Deve-se perguntar se há uma classe de perfis e uma ação microscópica bem definida cuja fonte satisfaça as equações de movimento, as restrições e condições de energia apropriadas. Uma alternativa controlada é estudar ondas conformes com dinâmica derivada de um campo escalar com ação explícita e comparar suas condições de energia com as do tensor geométrico acima.

Este estudo é independente da integração DAG da Etapa 178 e não a valida nem destrava a Etapa 179.
