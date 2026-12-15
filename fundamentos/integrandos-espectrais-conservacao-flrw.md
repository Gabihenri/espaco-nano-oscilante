# Integrandos espectrais de densidade e pressão e teste de conservação

**Data:** 15/12/2026  
**Fundo:** FLRW plano, \(a(\eta)=\eta^2\).  
**Campo:** escalar livre, massivo e minimamente acoplado, \(m=1\).  
**Escopo:** derivação dos integrandos por modo e teste da identidade de conservação. A integral renormalizada completa permanece em aberto.

## 1. Tensor energia-momento

Da ação
\[
S_\varphi=-\frac12\int d^4x\sqrt{-g}
[g^{\mu\nu}\nabla_\mu\varphi\nabla_\nu\varphi+m^2\varphi^2],
\]
segue
\[
T_{\mu\nu}=\nabla_\mu\varphi\nabla_\nu\varphi
-g_{\mu\nu}\left[\frac12(\nabla\varphi)^2+\frac12m^2\varphi^2\right].
\]
Em FLRW plano, \(ds^2=a^2(-d\eta^2+d\mathbf x^2)\), e \(v=a\varphi\), defina
\[
\mathcal H=\frac{a'}a,\qquad q_k=v_k'-\mathcal H v_k.
\]
Para modos normalizados pela convenção canônica \(v_kv_k^{*'}-v_k^*v_k'=i\), a densidade e a pressão são
\[
\rho=\int_0^\infty dk\,\rho_k,\qquad
\rho_k=\frac{k^2}{4\pi^2a^4}
\left[|q_k|^2+(k^2+m^2a^2)|v_k|^2\right],
\]
\[
p=\int_0^\infty dk\,p_k,\qquad
p_k=\frac{k^2}{4\pi^2a^4}
\left[|q_k|^2-\left(\frac{k^2}{3}+m^2a^2\right)|v_k|^2\right].
\]
A medida radial \(k^2dk/(2\pi^2)\) e o fator \(1/2\) do tensor estão incorporados nos integrandos acima. A pressão resulta da média isotrópica \(\langle k_i k_j\rangle=(k^2/3)\delta_{ij}\).

## 2. Conservação por modo

A equação dos modos é
\[
v_k''+[k^2+m^2a^2-a''/a]v_k=0.
\]
Com \(q_k=v_k'-\mathcal H v_k\), ela implica
\[
q_k'=-\mathcal H q_k-(k^2+m^2a^2)v_k.
\]
Definindo \(E_k=|q_k|^2+(k^2+m^2a^2)|v_k|^2\) e
\(P_k=|q_k|^2-(k^2/3+m^2a^2)|v_k|^2\), obtém-se
\[
E_k'-\mathcal H E_k+3\mathcal H P_k=0.
\]
Como \(\rho_k\) e \(p_k\) contêm \(a^{-4}\), segue
\[
\boxed{\rho_k'+3\mathcal H(\rho_k+p_k)=0.}
\]
A identidade é válida para cada solução exata do modo. Ela é uma consequência da equação de movimento e não uma hipótese adicional.

## 3. Subtração adiabática por modo

Para a frequência WKB \(W_k^{(0-4)}=\omega_k+W_k^{(2)}+W_k^{(4)}\), com
\[
\omega_k^2=k^2+m^2a^2,
\]
os módulos da solução WKB dão
\[
|v_k^{\rm WKB}|^2=\frac1{2W_k},\qquad
|q_k^{\rm WKB}|^2=
\frac{W_k^2+\left(\mathcal H+W_k'/(2W_k)\right)^2}{2W_k}.
\]
Substituir esses módulos nas expressões de \(\rho_k,p_k\) constrói os kernels de subtração. Para uma prescrição de quarta ordem, é necessário reter somente os termos de ordem adiabática zero, dois e quatro, expandindo os kernels consistentemente — não usar indiscriminadamente todos os produtos da frequência truncada sem reordená-los.

Formalmente,
\[
\rho_{\rm ren}=\int dk\,[\rho_k-\rho_k^{(0)}-\rho_k^{(2)}-\rho_k^{(4)}],
\quad
p_{\rm ren}=\int dk\,[p_k-p_k^{(0)}-p_k^{(2)}-p_k^{(4)}].
\]
A igualdade de conservação para os termos subtraídos deve ser demonstrada com a mesma expansão adiabática e o mesmo regulador nos dois componentes. Uma janela finita em \(k\), um corte UV independente ou uma prescrição IR incompatível pode deixar termos de superfície e defeitos aparentes.

## 4. Teste numérico

O verificador:
- verifica simbolicamente \(E_k'-\mathcal H E_k+3\mathcal H P_k=0\);
- integra modos exatos para \(a(\eta)=\eta^2\), \(m=1\), em uma janela temporal finita;
- constrói os kernels WKB de quarta ordem a partir de \(W_k\) e \(W_k'\);
- compara o defeito de conservação dos modos exatos com o defeito residual após subtração dos kernels truncados.

A integração usa \(k=8,16,32\) e dados iniciais WKB4 em \(\eta=0.8\). O teste de conservação dos modos exatos tem tolerância numérica \(2\times10^{-5}\). O defeito do kernel subtraído é reportado como diagnóstico; não é forçado a zero, pois a frequência truncada não é uma solução exata da equação dos modos.



## 4A. Resultados da execução CI final e ressalva sobre a subtração

A execução final 49629882125 foi aprovada. A identidade simbólica de conservação resultou exatamente zero. Para os modos exatos, o defeito relativo numérico foi:

| \(k\) | Defeito de conservação do modo exato |
|---:|---:|
| 8 | \(1.504159\times10^{-6}\) |
| 16 | \(1.471286\times10^{-6}\) |
| 32 | \(1.463645\times10^{-6}\) |

O diagnóstico dos kernels WKB brutos, normalizado pela escala do modo exato não subtraído, foi:

| \(k\) | Defeito bruto WKB / escala exata |
|---:|---:|
| 8 | \(4.292837\times10^{-6}\) |
| 16 | \(5.946470\times10^{-8}\) |
| 32 | \(2.080856\times10^{-9}\) |

A redução é compatível com melhora UV do truncamento nesta amostra. **Não demonstra conservação exata dos contratermos renormalizados.** O teste usa os kernels construídos com \(W^{(0)}+W^{(2)}+W^{(4)}\) sem reexpandir explicitamente cada produto e separar os graus adiabáticos. Esse procedimento permanece obrigatório antes de afirmar conservação após subtração.

A execução anterior falhou por um nome de variável obsoleto no diagnóstico; foi corrigido e a execução seguinte passou. A aprovação final corresponde ao código corrigido.

## 5. O que ainda não foi demonstrado

Esta etapa não calcula uma integral convergente de \(\langle T_{\mu\nu}\rangle_{\rm ren}\) em \(k\in[0,\infty)\). Permanecem:
1. expansão explícita dos kernels \(\rho_k,p_k\) em ordens adiabáticas separadas;
2. controle do infravermelho e escolha de estado global;
3. implementação de regulador comum e avaliação das integrais subtraídas;
4. verificação da conservação após remoção do regulador;
5. fixação das ambiguidades finitas por condições de renormalização.

A subtração WKB4 usada no teste numérico é uma aproximação local de alta frequência. O teste usa os kernels WKB brutos de \\(W^{(0)}+W^{(2)}+W^{(4)}\\), sem reexpansão explícita de cada produto por grau adiabático; portanto, a queda do defeito no UV é apenas um diagnóstico de consistência assintótica, não a demonstração de conservação dos contratermos renormalizados. Não equivale por si só a uma expectativa renormalizada completa nem prova que o mecanismo nano-oscilante tenha um tensor de campo escalar livre.

## 6. Próximo passo

Expandir simbolicamente \(\rho_k^{\rm WKB}\) e \(p_k^{\rm WKB}\) em graus adiabáticos 0, 2 e 4, comparar coeficientes com os contratermos geométricos esperados e só então implementar integração UV/IR regulada e teste de conservação no limite do regulador.
