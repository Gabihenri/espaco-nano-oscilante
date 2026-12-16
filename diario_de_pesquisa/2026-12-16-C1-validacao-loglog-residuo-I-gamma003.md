# Validação log-log do resíduo após o coeficiente I — resultado inconclusivo

**Data:** 16/12/2026  
**Estado:** CI aprovada; diagnóstico assintótico não homologado.  
**Verificador:** `verificadores/C1_validacao_loglog_residuo_I_gamma003.py`  
**Workflow:** `.github/workflows/C1-validacao-loglog-residuo-I-gamma003.yml`

## Objetivo

Testar numericamente as previsões formais para o resíduo da expansão de seis termos da dobra C1,

\[
x_\sigma=\sigma Cs+Ds^2+\sigma Es^3+Gs^4+\sigma Hs^5+Is^6,
\qquad s=\sqrt{\delta},
\]

que sugerem erro absoluto de ordem \(O(\delta^{7/2})\) e erro relativo normalizado por \(Cs\) de ordem \(O(\delta^3)\).

## Execução auditada

- Run corrigida: CI `49884584378`, job `153728961763`, conclusão `success`.
- Commit testado: `d86c7c3cb29e8d157f3629d4059783989b520e69`.
- A run anterior `49884538530` foi descartada: usava a associação incorreta entre erros absolutos e relativos.
- Três configurações DOP853, dez valores de \(\delta\), dois ramos: 60 raízes diretas.
- Deriva do ponto crítico: \(8,215650\times10^{-15}\).
- Deriva relativa máxima dos coeficientes: \(2,746692\times10^{-13}\).
- Deriva máxima das raízes entre configurações: \(4,796163\times10^{-14}\).
- Resíduo máximo de Liouville: \(8,770762\times10^{-15}\).
- Erro absoluto máximo: quatro termos \(1,240865\times10^{-8}\); cinco termos \(1,846286\times10^{-10}\); seis termos \(3,167633\times10^{-11}\).
- Ganho do sexto termo sobre o quinto no erro absoluto máximo: fator \(5,828600\).

A CI valida a execução, a estabilidade numérica dos coeficientes e a melhora na malha; isso não valida por si só a lei assintótica.

## Resultado das regressões

As inclinações log-log globais por configuração e ramo foram:

| Configuração | Ramo | Erro absoluto | Erro relativo normalizado |
|---|---:|---:|---:|
| 1 | − | 2,989483 | 2,489483 |
| 1 | + | 2,895309 | 2,395309 |
| 2 | − | 2,960452 | 2,460452 |
| 2 | + | 2,825609 | 2,325609 |
| 3 | − | 2,688687 | 2,188687 |
| 3 | + | 2,636025 | 2,136025 |

Faixas globais observadas: erro absoluto \([2,636025;2,989483]\); erro relativo \([2,136025;2,489483]\).

A sensibilidade à janela é substancial. As diferenças máximas entre inclinações nas duas janelas sobrepostas foram \(1,895988\), tanto para erro absoluto quanto para erro relativo. As janelas menores (δ ≤ 5,6×10⁻⁴) produziram inclinações absolutas entre 1,541 e 2,435 e relativas entre 1,041 e 1,935. Já a janela superior (δ ≥ 2,8×10⁻⁴) produziu inclinações absolutas entre 3,312 e 3,566 e relativas entre 2,812 e 3,066, próximas das previsões formais 3,5 e 3. O contraste é consistente com contaminação da janela inferior por piso numérico e/ou com transição de regime; ainda não distingue essas explicações.

## Decisão científica

**Resultado inconclusivo para a lei assintótica.** As regressões globais não se aproximam suficientemente das previsões \(3,5\) e \(3\), e a forte dependência da janela impede interpretar os ajustes como expoentes assintóticos. Não se deve declarar confirmadas as leis \(O(\delta^{7/2})\) e \(O(\delta^3)\).

A CI anterior sobre a lei do resíduo após H permanece válida para a expansão de cinco termos e sua faixa testada; não deve ser extrapolada automaticamente para o resíduo após I.

## Próximo passo

Investigar a resolução numérica do resíduo após I. O verificador atual usa aritmética dupla e raízes diretas de uma função próxima de zero; os erros muito pequenos podem sofrer cancelamento e contaminação por erro de integração/localização. A próxima validação deve:
1. estimar o piso de erro numérico variando tolerâncias, subdivisões e método de avaliação;
2. testar precisão estendida ou uma formulação que evite subtração catastrófica no deslocamento \(\Omega-\Omega_c\);
3. selecionar a janela somente depois de demonstrar uma faixa acima do piso numérico e abaixo da região dominada por termos superiores;
4. reportar separadamente os ramos e configurações, sem impor os expoentes esperados como critério de aprovação.

## Limitações

A análise é empírica em faixa finita. Não prova os limites \(\delta\to0\), convergência da série, raio rigoroso de convergência, completude global de raízes ou existência de um regime assintótico observável na precisão atual.
