- `C1_validacao_precisao_estendida_residuo_I_gamma003.py` — localiza 12 raízes de neutralidade em 40 e 60 dps, verifica Liouville e estima inclinações log-log separadas por ramo; CI 49901771561 aprovada, deriva máxima 5,5436213×10⁻⁴⁵, inclinações absolutas 3,4951/3,4389 e relativas 2,9951/2,9389. Coeficientes de entrada truncados; não é prova intervalar nem prova assintótica.
- `C1_diagnostico_piso_numerico_residuo_I_gamma003.py` — compara o sinal do resíduo da expansão de seis termos com a dispersão das raízes diretas entre três configurações DOP853; 60 raízes, CI 49892422797 aprovada, razão sinal/dispersão até 1,14×10⁴; ajustes condicionados próximos das ordens formais 3,5 e 3, sem prova assintótica.
- `C1_validacao_loglog_residuo_I_gamma003.py` — valida a expansão de seis termos em 60 raízes (dez valores de δ, dois ramos, três configurações DOP853) e calcula regressões log-log por ramo/configuração e janela; CI 49884584378 aprovada, mas as inclinações são sensíveis à janela e o diagnóstico assintótico é inconclusivo.
- `C1_lei_assintotica_residuo_H_gamma003.py` — compara inclinações log-log do erro absoluto e relativo por ramo/configuração, com diagnóstico da dispersão entre três configurações; CI 49870917385 em execução, sem resultados homologados.
- `C1_validacao_densa_expansao_cinco_termos_H_gamma003.py` — valida expansão de quatro e cinco termos em 15 valores de δ até 2×10⁻³, dois ramos e três configurações DOP853 (90 raízes); CI 49861561149 aprovada, erro relativo normalizado máximo 7,211154×10⁻⁸, ganho de 67,20773× no erro absoluto máximo e deriva máxima das raízes 3,541611×10⁻¹⁴.
- `C1_derivacao_variacional_H_dobra_gamma003.py` — deriva C,D,E,G,H por sensibilidades variacionais até ordem total seis; compara expansões de quatro e cinco termos em 36 raízes (seis δ, dois ramos, três configurações DOP853); CI 49856680561 aprovada, H = 0,06866250048427, erro relativo máximo normalizado 1,207288×10⁻⁸, ganho de 100,10× no erro absoluto máximo e erro máximo de Liouville 5,995204×10⁻¹⁵.
- `C1_derivacao_variacional_G_dobra_gamma003.py` — calcula C, D, E e G por sensibilidades variacionais totais até quinta ordem e compara expansões de três e quatro termos em 36 raízes; CI 49846576440 aprovada, G = −0,08270241182835, erro relativo máximo normalizado 1,208532×10⁻⁶, ganho de 38,78086× no erro absoluto máximo e erro máximo de Liouville 3,885781×10⁻¹⁵.
- `C1_derivacao_simbolica_G_dobra_gamma003.py` — verifica a extração do coeficiente s⁵, a fórmula fechada de G e sua independência do ramo; CI 49845066493 aprovada. A implementação variacional numérica correspondente está em validação separada.
- `C1_derivacao_simbolica_G_dobra_gamma003.py` — reconstrói a expansão multivariável formal e verifica a fórmula fechada de G e sua independência do sinal do ramo; CI 49845066493 pendente.
- `C1_extensao_dominio_expansao_tres_termos_E_variacional_gamma003.py` — estende a validação da expansão com E variacional a sete valores de δ até 10⁻³, dois ramos e três configurações (42 raízes); CI 49842424040 aprovada, erro relativo máximo 4,686793×10⁻⁵, ganho máximo 36,49781× frente a dois termos, deriva de raízes 1,609823×10⁻¹⁴ e erro máximo de Liouville 4,329870×10⁻¹⁵.
- `C1_validacao_expansao_tres_termos_E_variacional_gamma003.py` — testa a expansão de três termos com E variacional contra 48 raízes diretas (oito δ, dois ramos, três configurações); CI 49839817398 aprovada, erro relativo máximo normalizado 1,456498×10⁻⁶, erro absoluto máximo 8,338643×10⁻¹⁰, deriva de raízes 6,850076×10⁻¹⁴ e erro máximo de Liouville 4,551914×10⁻¹⁵.\n- `C1_derivacao_variacional_E_dobra_gamma003.py` — calcula C, D e E por sensibilidades variacionais mistas até quarta ordem; CI 49837163057 aprovada, E = 0,09524954217961, diferença relativa 6,615×10⁻⁵ frente à estimativa assintótica independente, deriva relativa dos coeficientes 6,728×10⁻¹⁴ e erro máximo de Liouville 3,109×10⁻¹⁵.
- `C1_termo_delta_tres_meios_dobra_gamma003.py` — estima empiricamente E por ajuste assintótico das raízes diretas e compara aproximações de um, dois e três termos; CI 49834462495 aprovada.
- `C1_refino_limiar_precisao_expansao_dobra_gamma003.py` — cinco amplitudes na faixa de transição E₂ = 10⁻⁴; CI 49834103052 aprovada.
- `C1_extensao_alcance_expansao_dobra_gamma003.py` — estende o teste de raízes diretas até δ = 10⁻⁴, em quatro amplitudes e três configurações; CI pendente.
- `C1_alcance_expansao_dobra_gamma003.py` — localiza diretamente as duas raízes de F em oito amplitudes e compara aproximações de um e dois termos em três configurações DOP853; CI pendente.
- `C1_expansao_ordem_superior_dobra_gamma003.py` — calcula Fεε, FεΩ e FΩΩΩ por sensibilidades variacionais e testa o termo de assimetria D da forma normal; CI 49828358967 aprovada, drift relativo dos coeficientes 1,077×10⁻¹⁴ e erro absoluto máximo nos centros 1,869×10⁻⁶.
- `C1_dobra_direta_traco_gamma003.py` — resolve F=0 e F_Ω=0 por sensibilidades variacionais e testa não degenerescência e forma normal de dobra; CI 49825253192 aprovada, drift crítico 2,554×10⁻¹⁵ e erro relativo máximo do coeficiente 1,991×10⁻⁷.\n- `C1_sensibilidade_implicita_traco_gamma003.py` — estima por diferenças centrais a derivada implícita das dez fronteiras antiperiódicas C1; CI 49821729934 aprovada, dispersão relativa máxima entre três escalas 2,092×10⁻⁵.
- `C1_validacao_antiperiodica_conjugacao_gamma003.py` — verifica conjugação das monodromias amortecida e transformada, traços antiperiódicos, Liouville e autovalores em dez raízes C1; CI 49820348468 aprovada.
- `C1_refino_fronteiras_neutras_gamma003.py` — refina dez brackets de μ=0 por bisseção, compara duas tolerâncias DOP853 e verifica λ_dom=−1; CI 49817805748 aprovada.\n- `C1_diagnostico_discriminante_neutralidade_gamma003.py` — mede discriminante, módulos dos multiplicadores e dez brackets de μ=0 em 5×81 pontos; CI 49815406435 aprovada.\n- `C1_rastreamento_multiplicadores_floquet_gamma003.py` — rastreia os dois multiplicadores da monodromia por associação de custo mínimo; controla Liouville, produto e transições real/complexo; CI em andamento.
- `C1_sensibilidade_fronteiras_gamma003.py` — calcula inclinações secantes e ajustes quadráticos descritivos das duas fronteiras e da largura; CI 49810039105 aprovada.
- `C1_expansao_dominio_frequencia_fourier_hill_gamma003.py` — amplia Ω para [0,6375; 0,6395] por monodromia DOP853; CI 49805011829 aprovada.\n- `C1_refinamento_local_sensibilidade_gamma003.py` — refina a janela em 81 frequências locais e compara fronteiras sob tolerâncias de integração distintas; CI em andamento.
- `C1_mapa_2d_fourier_hill_gamma003.py` — mapeia expoente e fronteiras neutras em 9×37 pontos; CI 49804302034 aprovada, uma componente positiva por linha.
- `C1_fronteira_neutra_fourier_hill_gamma003.py` — localiza raízes μq=0 por Fourier–Hill e compara com DOP853; CI 49803956122 aprovada, espalhamento das fronteiras entre truncagens inferior a 4,1×10⁻¹³.
- `C1_fourier_hill_expoente_gamma003.py` — determina expoente por matriz de Hill tridiagonal e compara com monodromia DOP853; CI 49803511793 aprovada, discrepância máxima 1,701×10⁻¹².
- `C1_mapeamento_mathieu_monodromia.py` — compara monodromias de q, y e Mathieu sob as transformações analíticas; CI 49802907402 aprovada, erros matriciais máximos inferiores a 8×10⁻¹⁵.
- `C1_validacao_independente_dop853_gamma003.py` — compara DOP853 com produto de exponenciais matriciais e verifica o determinante de Liouville; CI 49802386148 aprovada após correção documentada do fator de amortecimento.
- `C1_convergencia_banda_estreita_gamma003.py` — testa bordas, largura e máximo local com Δω = 2×10⁻⁷ e até 65536 subpassos; CI 49801939731 aprovada.
- `C1_banda_estreita_refino_espectral_gamma003.py` — refina a banda secundária em janela local com Δω = 10⁻⁶; CI 49801579192 aprovada, detectando a banda em todas as cinco amplitudes e três resoluções.
- `C1_refino_transicao_componentes_gamma003.py` — nove amplitudes e três resoluções temporais; CI 49799255691 aprovada, mostrando sensibilidade da banda estreita à resolução.
- [C1 vale entre picos](C1_vale_entre_picos_gamma003.py): mede o vale entre os dois máximos positivos e o número de componentes de μ>0 em duas resoluções temporais.
# Verificadores

- [C1 auditoria do pequeno expoente do segundo pico](C1_auditoria_limiar_pos_expoente_segundo_pico_gamma003.py): compara seis limiares explícitos em duas resoluções espectrais e temporais; CI 49790646233 aprovada, com uma divergência no limiar zero.

- [C1 varredura fina do onset do segundo pico](C1_varredura_fina_onset_segundo_pico_gamma003.py): refina o intervalo de amplitude em nove pontos, duas resoluções espectrais e duas temporais; detector local não certifica bifurcação contínua.

- [C1 refinamento do limiar do segundo pico](C1_refino_limiar_segundo_pico_gamma003.py): varre uma faixa estreita de amplitudes em duas resoluções espectrais e duas temporais; identifica limiar operacional na grade.

- [C1 rastreamento dos picos em todas as amplitudes](C1_rastreamento_picos_todas_amplitudes_gamma003.py): acompanha contagem e dois máximos locais positivos em 13 amplitudes, duas janelas espectrais e duas resoluções temporais; detecção em grade não equivale a topologia contínua.

Testes independentes para consistência dimensional, simetrias, limites de pequena amplitude, conservação covariante, recuperação do fundo FLRW e estabilidade numérica.

Registrar entradas, saídas esperadas, tolerâncias e versões das ferramentas. Um teste aprovado verifica apenas a propriedade que foi efetivamente codificada.

## Testes dimensionais recentes

- [Etapa 180 — normalização FLRW e escala comóvel](normalizacao_flrw_etapa180.py)
- [Etapa 181 — nondimensionalização do setor Hadamard](dimensoes_hadamard_etapa181.py)

## Benchmark estatístico C1

- [Ensemble de isotropização estatística](ensemble_isotropizacao_C1.py): testa a lei RMS (N^{-1/2}) para direções independentes isotrópicas e um controle angularmente enviesado. A propriedade verificada é apenas do tensor direcional proxy.

- [C1 pesos e correlações](C1_pesos_correlacoes.py): compara o número efetivo de modos para pesos desiguais e o aumento da anisotropia devido a pares correlacionados.

- [C1 tensor de tensão escalar](C1_tensao_campo_escalar.py): verifica a média de fase do gradiente de um campo escalar real e sua relação com o ensemble ponderado.

- [C1 fases correlacionadas](C1_fases_correlacionadas.py): compara o tensor médio analítico (B^TCB) com amostragem Monte Carlo para diferentes níveis de coerência.

- [C1 média temporal e frequências](C1_media_temporal_frequencias.py): compara covariância temporal analítica e quadratura direta para frequências degeneradas e separadas.

- [C1 Floquet/ressonância paramétrica](C1_floquet_ressonancia.py): calcula a monodromia de um oscilador linear com modulação periódica e verifica a banda primária.

- [C1 amplitude Floquet](C1_floquet_amplitude.py): mede largura e expoente máximo da primeira banda para quatro amplitudes de modulação.

- [C1 Floquet com amortecimento](C1_floquet_amortecimento.py): mede o limiar de modulação para superar amortecimento linear.

- [C1 limiar Floquet convergência](C1_floquet_limiar_convergencia.py): refina por bisseção o limiar de modulação e compara três resoluções temporais.

- [C1 mapa de estabilidade Floquet](C1_mapa_estabilidade_floquet.py): calcula o máximo do expoente líquido no plano amplitude-amortecimento.

- [C1 bandas secundárias Floquet](C1_bandas_secundarias_floquet.py): varre as línguas de instabilidade de Mathieu próximas a 2ω₀/n.

- [C1 convergência das bandas secundárias](C1_convergencia_bandas_secundarias.py): refinamento separado da malha espectral e temporal para ordens 3 e 4.

- [C1 bandas secundárias amortecidas](C1_bandas_secundarias_amortecidas.py): testa sobrevivência das bandas Mathieu de ordens 2–4 sob amortecimento.

- [C1 mapa de limiares amortecidos](C1_mapa_limiares_bandas_amortecidas.py): varredura discreta de amplitude, amortecimento e ordens 2–4.

- [C1 refinamento dos limiares amortecidos](C1_refinamento_limiares_bandas_amortecidas.py): bisseção dos quatro brackets detectados, com verificações de sensibilidade espectral e temporal.

- [C1 varredura adaptativa das bandas secundárias amortecidas](C1_varredura_adaptativa_bandas_secundarias.py): examina ordens 3 e 4 em cinco amortecimentos, com grade espectral e temporal refinadas; ausência de detecção permanece inconclusiva.

- [C1 refinamento de bandas em janelas ampliadas](C1_refinamento_janelas_ampliadas_bandas.py): reavalia brackets das ordens 3 e 4 com janelas espectrais ampliadas e controles de resolução.

- [C1 interpolação subgrade do pico espectral](C1_pico_interpolacao_subgrade_gamma003.py): estima o vértice parabólico local em torno do máximo Floquet amostrado e audita sua estabilidade entre resoluções.

- [C1 janela espectral e máximos concorrentes](C1_janela_espectral_maximos_concorrentes_gamma003.py): audita dependência do pico Floquet em relação à janela e procura máximos locais positivos concorrentes.

- [C1 domínio espectral ampliado](C1_dominio_espectral_ampliado_gamma003.py): amplia a janela para localizar máximos interiores e registrar picos locais positivos concorrentes no toy model de Mathieu.

- [C1 convergência dos picos concorrentes](C1_picos_concorrentes_convergencia_gamma003.py): compara frequência, expoente e curvatura dos dois maiores máximos locais entre resoluções temporais.
- `C1_rastreamento_multiplicadores_floquet_gamma003.py` — rastreia os dois multiplicadores da monodromia por associação de custo mínimo; controla Liouville, produto e transições real/complexo; CI 49812608851 aprovada.
- `C1_diagnostico_discriminante_neutralidade_gamma003.py` — mede discriminante, módulos dos multiplicadores e brackets de μ=0 em 5×81 pontos; CI pendente.
