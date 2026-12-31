## Auditoria de publicação — 31/12/2026

- **GitHub Pages:** execução `52854280895` falhou na habilitação inicial. O PR #6 ativou `enablement: true`, mas não forneceu token não padrão; o log confirma `Resource not accessible by integration`. Correção operacional de menor privilégio: habilitar Pages uma vez nas configurações do repositório com origem GitHub Actions e retirar `enablement: true` do workflow. Nenhuma publicação posterior foi confirmada. [Registro da auditoria](diario_de_pesquisa/2026-12-31-auditoria-falha-publicacao-pages.md).

# Atualização operacional — 22/12/2026

- **PR #1 integrado:** workflow manual isolado de diagnóstico C1 e preservação de logs incorporado à `main`; merge commit `e012967616b3eac6a30981547f21194a900ae179`.
- **Workflow ativo:** ID `463920563`, arquivo `.github/workflows/C1-recalculo-coeficientes-precisao-arbitraria-diagnostico.yml`.
- **Execução diagnóstica:** nenhuma execução `workflow_dispatch` localizada para o commit documental atual `4f2f52c1db6b381f3a9e8e9561845894d76dfce6`; não há Run ID/log/artefato para análise. Integração não equivale a execução.
- **Registro detalhado:** [integração PR #1 e estado do diagnóstico C1](diario_de_pesquisa/2026-12-22-integracao-pr1-diagnostico-C1.md).
- **Ressalva:** resultados C1 anteriores continuam sujeitos às limitações já documentadas; não inferir convergência rigorosa nem consequência física a partir de estabilidade numérica isolada.

---

- **Contextualização histórica:** [história dos operadores periódicos](literatura/contextualizacao-historica-operadores-periodicos.md) — roteiro historiográfico inicial, com cronologia, fontes e protocolo de pesquisa para o futuro livro.
## Catálogo visual

- [Catálogo visual](catalogo-visual/README.md) — inventário inicial, padrão de metadados, ferramentas e critérios de reprodução para espectros, mapas de estabilidade, resíduos e diagramas.

- **Quarta ordem analítica k=3,4:** recorrência formal de Fourier fornece `c4(3)=67711/4000` e `c4(4)=35651/4320`, com janelas truncadas J=4,5,6 concordantes. Expansões locais registradas na seção 14 do documento Etapa 186; escopo restrito ao perfil cos(kx).
- **Precisão da expansão k=3,4:** O(ε⁴) após o termo quadrático agora é justificado ramo a ramo pela decomposição em classes de Fourier módulo k; a paridade do menor autovalor, sozinha, não seria suficiente. Escopo: perfil exatamente cos(kx), autovalor simples e isolado dentro de cada classe. Ver seção 13 do documento Etapa 186.
- **Quarta ordem espectral, k=1,3,4:** ajuste de [λ₁−1−c₂ε²]/ε⁴ em N=81,121,161 sugere coeficientes 0,59606; 16,92715; 8,25246. Evidência numérica grid-stable, não prova nem coeficientes exatos. Teste aprovado na CI #26 (run `50163513106`); ver seção 12 do documento Etapa 186.
- **Modo k=2 — termo quadrático:** coeficiente +1 derivado analiticamente por redução de Schur do lápis generalizado; para o ramo inferior, λ₁=1−2|ε|+ε²+o(ε²). A CI #25 (run `50162565301`) valida o teste numérico auxiliar, não a prova. Escopo: perfil cos(2x), problema periódico especificado. Ver seção 11 do documento de perturbação Etapa 186.
- **Convergência em resolução dos coeficientes de segunda ordem (Etapa 186):** teste em N=41,61,81 para k=1,3,4 e ε=0,0025; dispersão inferior a 10⁻⁷. CI #24 run `50161828862` aprovada, 19/19 testes. Ver `fundamentos/perturbacao-do-hiato-espectral-modo-degenerado-k2-etapa186-2026-12-17.md`.
- **CI dos coeficientes espectrais de segunda ordem aprovada:** run `50159119982`, job `tests` e regressão Etapa 185 concluídos com sucesso. Teste adicional valida numericamente os coeficientes previstos para k=1,3,4; a CI não substitui a derivação analítica.
- **Coeficientes de segunda ordem do hiato (Etapa 186):** derivação por perturbação de formas generalizadas e acoplamento aos modos complementares: k=1, −5/6; k=3, −41/10; k=4, −19/6. A paridade exata elimina termos ímpares seguintes, dando λ₁=1+cₖε²+O(ε⁴). Teste numérico em N=81 e ε=0,01; 0,005; 0,0025 adicionado; CI pendente. Ver `fundamentos/perturbacao-do-hiato-espectral-modo-degenerado-k2-etapa186-2026-12-17.md`.
- **Prova da paridade em ε e cúspide de k=2:** translação x↦x+π/k leva cos(kx) a −cos(kx), dando equivalência unitária dos problemas contínuos em ±ε. Com o splitting de primeira ordem, λ₁(ε,2)=1−2|ε|+O(ε²); para k=1,3,4, o termo linear desaparece e a expansão começa em ordem ε². CI #22 confirma a simetria na discretização N=41.
- **Simetria do hiato sob inversão de amplitude:** CI #22 aprovada (17/17 testes, run `50156183811`); teste confirma λ₁,N(+ε,k)=λ₁,N(−ε,k) para k=1,2,3,4 em N=41. A simetria é compatível com translação de meia-período do perfil cos(kx); para k=2, a ramificação inferior gera comportamento de cúspide em |ε|.
- **Derivação da divisão linear do hiato em k=2 (Etapa 186):** `fundamentos/perturbacao-do-hiato-espectral-modo-degenerado-k2-etapa186-2026-12-17.md`. No problema contínuo periódico, cos(2x) acopla diretamente os modos degenerados exp(±ix), produzindo previsão λ1(ε)=1−2ε+O(ε²) para ε>0; para k=1,3,4 a matriz de primeira ordem no autoespaço fundamental é nula. Testes numéricos de inclinação adicionados no commit `146317f0`; CI #21 aprovada (16/16 testes, run `50155845345`), incluindo inclinação linear em k=2 e ausência de termo linear para k=1,3,4.
- **Varredura exploratória do hiato espectral:** para N=41, o hiato diminuiu com ε nas amostras testadas; em k=2 caiu de 1 para aproximadamente 0,811034 em ε=0,10, enquanto em k=1 caiu para 0,991726. Teste inicial de sensibilidade homologado pela CI #19 (14/14 testes, run `50155423564`); regressão ampliada para k=1,2,3,4 no commit `8a28726b`, aguardando execução de CI. Ver seção 7 de `fundamentos/hiato-espectral-e-desigualdade-de-poincare-ponderada-etapa185.md`.
- **Correção de Nyquist na Etapa 185:** hiato espectral e Poincaré ponderada agora restritos a grades ímpares; rotina verifica nulidade exatamente um, rejeita N par e teste compara N=25,33,41. CI #18 aprovada, 13/13 testes (run `50154942771`). Fundamentação atualizada em `fundamentos/hiato-espectral-e-desigualdade-de-poincare-ponderada-etapa185.md`.
- **Hiato espectral/Poincaré ponderada homologados — Etapa 185:** CI #16 run `50154543406`, job `154660811549`, sucesso, **11/11 testes** no commit testado `2843ed2d3bc35e867ad1fa6078122c0255680355`. O teste `test_weighted_spectral_gap_and_poincare_bound` passou; relatório atualizado em `simulacoes/etapa-185-teste-espectral-fluxo-calor-geometrico.md`.
- **Hiato espectral e Poincaré ponderada — Etapa 185:** demonstração finito-dimensional de λ₁>0 no subespaço de média ponderada nula e limite `||u(s)||_W ≤ exp(−λ₁s)||u(0)||_W`. Código e teste de Rayleigh adicionados; CI #16 run `50154543406` ainda pendente. Ver `fundamentos/hiato-espectral-e-desigualdade-de-poincare-ponderada-etapa185.md`.
- **Dissipação ponderada homologada — Etapa 185:** CI #13 run `50154097703`, job `154659233828`, sucesso no commit testado `a1389374d460814d4a230efbcce1004fc0a7706f`. Os testes adicionais confirmam norma L2 ponderada não crescente e conservação da massa ponderada. Demonstração em `fundamentos/identidade-dissipacao-energia-ponderada-etapa185.md`; relatório atualizado em `simulacoes/etapa-185-teste-espectral-fluxo-calor-geometrico.md`.
- **Validação da dissipação ponderada — histórico CI:** documentadas em `fundamentos/identidade-dissipacao-energia-ponderada-etapa185.md` as falhas sintáticas dos runs #10 e #11 (sequências literais `\\n` no módulo de testes), corrigidas no commit `b90e9f9da90ef490556fbf0e5878ebb33683bf6b`. CI #12, run `50153904215`, acionada para o commit corretivo; aguardando conclusão. Não homologar os novos testes antes do sucesso.
- **Identidade de dissipação da energia ponderada — Etapa 185:** `fundamentos/identidade-dissipacao-energia-ponderada-etapa185.md`. Demonstração algébrica de que `A_h=W⁻¹(−DᵀKD)` é auto-adjunto e semidefinido negativo no produto interno W; logo a norma L2 ponderada é não crescente e a massa ponderada é conservada quando `D·1=0`. Testes automatizados adicionados; CI #10 run `50153663371` ainda em execução no momento do registro.
- **Homologação Etapa 185 — CI #9:** run `50153025343`, commit `8045394315dd41348ec4c21e025a3fe497ae3031`; job `tests` concluído com sucesso. O relatório `simulacoes/etapa-185-teste-espectral-fluxo-calor-geometrico.md` registra a bateria ampliada de oito testes e a auditoria dimensional de s. O parâmetro s continua adimensional; a conversão condicional para tempo físico exige L e κ ainda não identificados.
- **Auditoria dimensional do parâmetro de semigrupo s — Etapa 185:** `fundamentos/auditoria-dimensional-parametro-semigrupo-etapa185.md`. No cálculo atual, s é adimensional. Se, condicionalmente, o operador representar difusão física em domínio de período L com difusividade κ, então t = s L²/(4π²κ). Não há ainda L ou κ físicos identificados; não converter s em segundos nem associá-lo à dinâmica da métrica.
- **Etapa 185 — expansão de Duhamel até segunda ordem e resto direto do operador:** o erro da evolução de segunda ordem e o resto de Taylor do operador discreto escalam como O(ε³) nos parâmetros testados. CI GitHub Actions #8 (run `50152843372`, commit `0d9e7c19cf672aa5b805dff71c06c8533afd3e67`): 8/8 testes aprovados; log confirma `Ran 8 tests` e `OK`.
- **CI Etapa 185 homologada:** GitHub Actions #2 (run ID 50152227746), disparada pelo commit `0aa665a69cd5ff21adb468b911dd3dd47481ae37`; job `tests` e etapa de regressão concluídos com `success`, incluindo a extensão de amplitude até ε=0,005.
- **Extensão do teste de amplitude da Etapa 185:** `simulacoes/auditoria-reproducao-independente-etapa185-2026-12-17.md`; cinco testes no arquivo de regressão, incluindo resto quadrático até ε=0,005. Reproduzido localmente; CI remota ainda não confirmada.
- **Auditoria independente da Etapa 185 (17/12/2026):** `simulacoes/auditoria-reproducao-independente-etapa185-2026-12-17.md`. Reimplementação e reprodução dos quatro critérios: 4/4 aprovados; varredura N=64,96,128,192 confirmada em três combinações (q,k,s). CI remota continua não confirmada.
## Etapa 185 — teste espectral do fluxo de calor geométrico
- [Relatório](simulacoes/etapa-185-teste-espectral-fluxo-calor-geometrico.md) — bandas laterais q±k observadas; erro de primeira ordem O(ε²); erro de segunda ordem e resto direto do operador O(ε³) nos casos testados; convergência em N=64,96,128,192 para três pares (q,k,s); CI #8 aprovada com 8/8 testes.
- [Implementação](simulacoes/etapa185_fluxo_calor_geometrico_modos_laterais.py)
- [Testes](simulacoes/test_etapa185_fluxo_calor_geometrico.py)
- [Workflow de CI](.github/workflows/etapa185-fluxo-calor-geometrico.yml) — CI #8 aprovada (run `50152843372`), 8/8 testes.

## Etapa 184 — Laplaciano geométrico e filtro gaussiano
- [Derivação](fundamentos/etapa-184-laplaciano-geometrico-filtro-gaussiano.md) — demonstra que o Laplace–Beltrami da métrica conforme não é o Laplaciano plano; primeira ordem acopla modos laterais (q\pm k). Próximo: teste espectral numérico. Não identifica o filtro com dinâmica da métrica.

## C1 — validação em precisão estendida do resíduo após I — CI 49901771561 aprovada; 12 raízes, inclinações log-log próximas de 3,5 e 3, lei assintótica ainda não provada
- [Diário e auditoria](diario_de_pesquisa/2026-12-16-C1-validacao-precisao-estendida-residuo-I-gamma003.md)
- [Verificador](verificadores/C1_validacao_precisao_estendida_residuo_I_gamma003.py)
- [Workflow](.github/workflows/C1-validacao-precisao-estendida-residuo-I-gamma003.yml)

## C1 — diagnóstico do piso numérico do resíduo após I — CI 49892422797 aprovada; janela detectável a partir de δ≈5,6×10⁻⁴, inclinações próximas de 3,5 e 3, sem prova assintótica
- [Diário e auditoria](diario_de_pesquisa/2026-12-16-C1-diagnostico-piso-numerico-residuo-I-gamma003.md)
- [Verificador](verificadores/C1_diagnostico_piso_numerico_residuo_I_gamma003.py)
- [Workflow](.github/workflows/C1-diagnostico-piso-numerico-residuo-I-gamma003.yml)
- [Verificador](verificadores/C1_diagnostico_piso_numerico_residuo_I_gamma003.py)
- [Workflow](.github/workflows/C1-diagnostico-piso-numerico-residuo-I-gamma003.yml)

## C1 — validação log-log do resíduo após I — CI 49884584378 aprovada; diagnóstico inconclusivo, regressões sensíveis à janela
- [Diário e auditoria](diario_de_pesquisa/2026-12-16-C1-validacao-loglog-residuo-I-gamma003.md)
- [Verificador](verificadores/C1_validacao_loglog_residuo_I_gamma003.py)
- [Workflow](.github/workflows/C1-validacao-loglog-residuo-I-gamma003.yml)

## C1 — derivação variacional do coeficiente I da dobra — CI em execução; termo comum \(Is^6\), extração de \([s^7]\) por sensibilidades até ordem total sete
- [Derivação formal](modelo/C1-derivacao-coeficiente-I-dobra-gamma003.md)
- [Diário](diario_de_pesquisa/2026-12-16-C1-derivacao-variacional-I-dobra-gamma003.md)
- [Verificador](verificadores/C1_derivacao_variacional_I_dobra_gamma003.py)
- [Workflow](.github/workflows/C1-derivacao-variacional-I-dobra-gamma003.yml)

## C1 — lei assintótica do resíduo da expansão de cinco termos com H — CI 49870917385 aprovada; 90 raízes, inclinações absolutas 2,927–3,069 e relativas 2,427–2,569, compatíveis com 3 e 2,5 na faixa testada
- [Modelo e protocolo](modelo/C1-lei-assintotica-residuo-expansao-H-gamma003.md)
- [Diário](diario_de_pesquisa/2026-12-16-C1-lei-assintotica-residuo-expansao-H-gamma003.md)
- [Verificador](verificadores/C1_lei_assintotica_residuo_H_gamma003.py)
- [Workflow](.github/workflows/C1-lei-assintotica-residuo-H-gamma003.yml)

## C1 — validação densa da expansão de cinco termos com H — CI 49861561149 aprovada; 90 raízes até δ = 2×10⁻³, erro relativo normalizado máximo 7,211154×10⁻⁸ e ganho de 67,21× no erro absoluto máximo
- [Verificador](verificadores/C1_validacao_densa_expansao_cinco_termos_H_gamma003.py)
- [Workflow](.github/workflows/C1-validacao-densa-expansao-cinco-termos-H-gamma003.yml)
- [Diário](diario_de_pesquisa/2026-12-16-C1-validacao-densa-expansao-cinco-termos-H-gamma003.md)

## C1 — derivação variacional do coeficiente H da dobra — CI 49856680561 aprovada; H = 0,06866250048427; 36 raízes em três configurações, erro relativo máximo 1,207288×10⁻⁸ e ganho de 100,10× frente a quatro termos
- [Diário](diario_de_pesquisa/2026-12-16-C1-derivacao-variacional-H-dobra-gamma003.md)
- [Derivação formal](modelo/C1-derivacao-coeficiente-H-dobra-gamma003.md)
- [Verificador variacional](verificadores/C1_derivacao_variacional_H_dobra_gamma003.py)
- [Workflow](.github/workflows/C1-derivacao-variacional-H-dobra-gamma003.yml)

## C1 — derivação variacional do coeficiente G da dobra — CI 49846576440 aprovada; G = −0,08270241182835; 36 raízes, ganho de 38,78× no erro absoluto máximo
- [Diário](diario_de_pesquisa/2026-12-16-C1-derivacao-variacional-G-dobra-gamma003.md)
- [Verificador](verificadores/C1_derivacao_variacional_G_dobra_gamma003.py)
- [Workflow](.github/workflows/C1-derivacao-variacional-G-dobra-gamma003.yml)

## C1 — derivação simbólica do coeficiente G — CI 49845066493 aprovada; fórmula comum aos dois ramos validada simbolicamente; derivação numérica pendente
- [Diário](diario_de_pesquisa/2026-12-16-C1-derivacao-simbolica-G-dobra-gamma003.md)
- [Derivação](modelo/C1-derivacao-coeficiente-G-dobra-gamma003.md)
- [Verificador simbólico](verificadores/C1_derivacao_simbolica_G_dobra_gamma003.py)
- [Workflow simbólico](.github/workflows/C1-derivacao-simbolica-G-dobra-gamma003.yml)
- [Verificador variacional em desenvolvimento](verificadores/C1_derivacao_variacional_G_dobra_gamma003.py)

## C1 — derivação formal do coeficiente G da dobra — fórmula obtida pela condição de ordem s⁵; CI simbólica 49845066493 pendente
- [Derivação](modelo/C1-derivacao-coeficiente-G-dobra-gamma003.md)
- [Verificador simbólico](verificadores/C1_derivacao_simbolica_G_dobra_gamma003.py)
- [Workflow](.github/workflows/C1-derivacao-simbolica-G-dobra-gamma003.yml)

## C1 — extensão do domínio da expansão de três termos com E variacional — CI 49842424040 aprovada; 42 raízes até δ = 10⁻³, erro relativo máximo 4,686793×10⁻⁵ e ganho máximo 36,50× frente à expansão de dois termos
- [Diário](diario_de_pesquisa/2026-12-16-C1-extensao-dominio-expansao-tres-termos-E-variacional-gamma003.md)
- [Verificador](verificadores/C1_extensao_dominio_expansao_tres_termos_E_variacional_gamma003.py)
- [Workflow](.github/workflows/C1-extensao-dominio-expansao-tres-termos-E-variacional-gamma003.yml)

## C1 — validação da expansão de três termos com E variacional — CI 49839817398 aprovada; 48 raízes, erro relativo máximo 1,456498×10⁻⁶ e ganho máximo 115,23× frente à expansão de dois termos\n- [Diário](diario_de_pesquisa/2026-12-16-C1-validacao-expansao-tres-termos-E-variacional-gamma003.md)\n- [Verificador](verificadores/C1_validacao_expansao_tres_termos_E_variacional_gamma003.py)\n- [Workflow](.github/workflows/C1-validacao-expansao-tres-termos-E-variacional-gamma003.yml)\n\n## C1 — derivação variacional do coeficiente E — CI 49837163057 aprovada; E = 0,09524954217961, diferença relativa 6,615×10⁻⁵ em relação à estimativa assintótica independente
- [Diário](diario_de_pesquisa/2026-12-16-C1-derivacao-variacional-E-dobra-gamma003.md)
- [Verificador](verificadores/C1_derivacao_variacional_E_dobra_gamma003.py)
- [Workflow](.github/workflows/C1-derivacao-variacional-E-dobra-gamma003.yml)

## C1 — termo de ordem δ^(3/2) da expansão local da dobra — CI 49834462495 aprovada
- [Diário](diario_de_pesquisa/2026-12-16-C1-termo-delta-tres-meios-dobra-gamma003.md)
- [Verificador](verificadores/C1_termo_delta_tres_meios_dobra_gamma003.py)
- [Workflow](.github/workflows/C1-termo-delta-tres-meios-dobra-gamma003.yml)

## C1 — refinamento do limiar de precisão da expansão local da dobra — CI 49834103052 aprovada; limiar E₂ = 10⁻⁴ entre δ = 5,75×10⁻⁵ e 6,0×10⁻⁵
- [Diário](diario_de_pesquisa/2026-12-16-C1-refino-limiar-precisao-expansao-dobra-gamma003.md)
- [Verificador](verificadores/C1_refino_limiar_precisao_expansao_dobra_gamma003.py)
- [Workflow](.github/workflows/C1-refino-limiar-precisao-expansao-dobra-gamma003.yml)

## C1 — extensão do alcance da expansão local da dobra (γ = 0,03) — CI 49833948822 aprovada; 24 raízes até δ = 10⁻⁴; erro relativo corrigido máximo 1,678274×10⁻⁴
- [Diário](diario_de_pesquisa/2026-12-16-C1-extensao-alcance-expansao-dobra-gamma003.md)
- [Verificador](verificadores/C1_extensao_alcance_expansao_dobra_gamma003.py)
- [Workflow](.github/workflows/C1-extensao-alcance-expansao-dobra-gamma003.yml)

## C1 — alcance numérico da expansão local da dobra (γ = 0,03) — CI 49831508957 aprovada; 48 raízes, erro relativo corrigido máximo 1,66834×10⁻⁵ e ganho máximo 298,8×
- [Diário](diario_de_pesquisa/2026-12-16-C1-alcance-expansao-dobra-gamma003.md)
- [Verificador](verificadores/C1_alcance_expansao_dobra_gamma003.py)
- [Workflow](.github/workflows/C1-alcance-expansao-dobra-gamma003.yml)

## C1 — expansão de ordem superior da dobra (γ = 0,03) — CI 49828358967 aprovada; coeficientes C e D estáveis em três configurações e centros de cinco janelas validados
- [Diário e protocolo](diario_de_pesquisa/2026-12-16-C1-expansao-ordem-superior-dobra-gamma003.md)
- [Verificador](verificadores/C1_expansao_ordem_superior_dobra_gamma003.py)
- [Workflow](.github/workflows/C1-expansao-ordem-superior-dobra-gamma003.yml)

## C1 — teste direto de dobra não degenerada pela função de traço (γ = 0,03) — CI 49825253192 aprovada; ponto crítico estável em três configurações, forma normal com erro relativo máximo 1,991×10⁻⁷\n- [Diário e estado](diario_de_pesquisa/2026-12-16-C1-dobra-direta-traco-gamma003.md)\n- [Verificador](verificadores/C1_dobra_direta_traco_gamma003.py)\n- [Workflow](.github/workflows/C1-dobra-direta-traco-gamma003.yml)\n\n## C1 — sensibilidade implícita das fronteiras pela função de traço (γ = 0,03) — CI 49821729934 aprovada; dez raízes, dispersão relativa máxima 2,092×10⁻⁵
- [Diário e estado](diario_de_pesquisa/2026-12-16-C1-sensibilidade-implicita-traco-gamma003.md)
- [Verificador](verificadores/C1_sensibilidade_implicita_traco_gamma003.py)
- [Workflow](.github/workflows/C1-sensibilidade-implicita-traco-gamma003.yml)

## C1 — validação cruzada da neutralidade antiperiódica (γ = 0,03) — CI 49820348468 aprovada; dez raízes, conjugação matricial e condições de traço verificadas com resíduos abaixo de 8,5×10⁻¹⁵
- [Diário](diario_de_pesquisa/2026-12-16-C1-validacao-antiperiodica-conjugacao-gamma003.md)
- [Verificador](verificadores/C1_validacao_antiperiodica_conjugacao_gamma003.py)
- [Workflow](.github/workflows/C1-validacao-antiperiodica-conjugacao-gamma003.yml)

## C1 — refinamento das dez fronteiras neutras amortecidas (γ = 0,03) — CI 49817805748 aprovada; multiplicador neutro λ = −1 nas dez raízes; deslocamento máximo 4,023×10⁻¹³
- [Diário](diario_de_pesquisa/2026-12-16-C1-refino-fronteiras-neutras-gamma003.md)
- [Verificador](verificadores/C1_refino_fronteiras_neutras_gamma003.py)
- [Workflow](.github/workflows/C1-refino-fronteiras-neutras-gamma003.yml)

## C1 — diagnóstico do discriminante e da neutralidade (γ = 0,03) — CI 49815406435 aprovada; dez brackets de mudança de sinal em 5×81 pontos
- [Diário](diario_de_pesquisa/2026-12-16-C1-diagnostico-discriminante-neutralidade-gamma003.md)
- [Verificador](verificadores/C1_diagnostico_discriminante_neutralidade_gamma003.py)
- [Workflow](.github/workflows/C1-diagnostico-discriminante-neutralidade-gamma003.yml)

## C1 — rastreamento dos dois multiplicadores de Floquet (γ = 0,03) — CI 49812608851 aprovada; 5×81 pontos, sem ambiguidades ou transições real/complexo
- [Diário](diario_de_pesquisa/2026-12-16-C1-rastreamento-multiplicadores-floquet-gamma003.md)
- [Verificador](verificadores/C1_rastreamento_multiplicadores_floquet_gamma003.py)
- [Workflow](.github/workflows/C1-rastreamento-multiplicadores-floquet-gamma003.yml)

## C1 — sensibilidades locais das fronteiras neutras (γ = 0,03) — CI 49810039105 aprovada; largura crescente e fronteiras com inclinações de sinais opostos
- [Diário](diario_de_pesquisa/2026-12-16-C1-sensibilidade-fronteiras-gamma003.md)
- [Verificador](verificadores/C1_sensibilidade_fronteiras_gamma003.py)
- [Workflow](.github/workflows/C1-sensibilidade-fronteiras-gamma003.yml)

## C1 — expansão do domínio de frequência por monodromia direta — CI 49805011829 aprovada; cinco amplitudes, uma componente interior detectada por linha
- [Modelo](modelo/C1-expansao-dominio-frequencia-fourier-hill-gamma003.md)
- [Diário](diario_de_pesquisa/2026-12-16-C1-expansao-dominio-frequencia-fourier-hill-gamma003.md)
- [Verificador](verificadores/C1_expansao_dominio_frequencia_fourier_hill_gamma003.py)

## C1 — refinamento local e sensibilidade das fronteiras — CI em andamento
- [Diário](diario_de_pesquisa/2026-12-16-C1-refinamento-local-sensibilidade-gamma003.md)
- [Verificador](verificadores/C1_refinamento_local_sensibilidade_gamma003.py)
- [Workflow](.github/workflows/C1-refinamento-local-sensibilidade-gamma003.yml)

## C1 — mapa local 2D de estabilidade por Fourier–Hill — CI 49804302034 aprovada; uma componente positiva por linha em 9 amplitudes e 37 frequências
- [Modelo](modelo/C1-mapa-2d-fourier-hill-gamma003.md)
- [Diário](diario_de_pesquisa/2026-12-16-C1-mapa-2d-fourier-hill-gamma003.md)
- [Verificador](verificadores/C1_mapa_2d_fourier_hill_gamma003.py)
- [Workflow](.github/workflows/C1-mapa-2d-fourier-hill-gamma003.yml)

## C1 — fronteira neutra amortecida por Fourier–Hill — CI 49803956122 aprovada; largura crescente em cinco amplitudes, raízes verificadas por DOP853
- [Modelo](modelo/C1-fronteira-neutra-fourier-hill-gamma003.md)
- [Diário](diario_de_pesquisa/2026-12-16-C1-fronteira-neutra-fourier-hill-gamma003.md)
- [Verificador](verificadores/C1_fronteira_neutra_fourier_hill_gamma003.py)
- [Workflow](.github/workflows/C1-fronteira-neutra-fourier-hill-gamma003.yml)

## C1 — expoente de Floquet independente por Fourier–Hill — CI 49803511793 aprovada; discrepância máxima de 1,701×10⁻¹²
- [Modelo](modelo/C1-fourier-hill-expoente-gamma003.md)
- [Diário](diario_de_pesquisa/2026-12-16-C1-fourier-hill-expoente-gamma003.md)
- [Verificador](verificadores/C1_fourier_hill_expoente_gamma003.py)
- [Workflow](.github/workflows/C1-fourier-hill-expoente-gamma003.yml)

## C1 — verificação da transformação para Mathieu por monodromia — CI 49802907402 aprovada; erros matriciais máximos abaixo de 8×10⁻¹⁵
- [Modelo](modelo/C1-mapeamento-mathieu-monodromia.md)
- [Diário](diario_de_pesquisa/2026-12-16-C1-mapeamento-mathieu-monodromia.md)
- [Verificador](verificadores/C1_mapeamento_mathieu_monodromia.py)
- [Workflow](.github/workflows/C1-mapeamento-mathieu-monodromia.yml)

## C1 — correspondência exata com Mathieu
- [Derivação](modelo/C1-mapeamento-mathieu.md)
- [Diário](diario_de_pesquisa/2026-12-17-C1-mapeamento-mathieu.md)

## C1 — validação independente DOP853 da monodromia (γ = 0,03) — CI 49802386148 aprovada; traço e expoentes concordantes
- [Modelo](modelo/C1-validacao-independente-dop853-gamma003.md)
- [Diário](diario_de_pesquisa/2026-12-17-C1-validacao-independente-dop853-gamma003.md)
- [Verificador](verificadores/C1_validacao_independente_dop853_gamma003.py)
- [Workflow](.github/workflows/C1-validacao-independente-dop853-gamma003.yml)

## C1 — convergência fina da banda estreita (γ = 0,03) — CI 49801939731 aprovada; banda persistente e posição do máximo convergente
- [Modelo](modelo/C1-convergencia-banda-estreita-gamma003.md)
- [Diário](diario_de_pesquisa/2026-12-17-C1-convergencia-banda-estreita-gamma003.md)
- [Verificador](verificadores/C1_convergencia_banda_estreita_gamma003.py)
- [Workflow](.github/workflows/C1-convergencia-banda-estreita-gamma003.yml)

## C1 — refinamento espectral local da banda estreita (γ = 0,03) — CI 49801579192 aprovada; banda persistente na faixa local, com correção da interpretação de onset por subamostragem global
- [Modelo](modelo/C1-banda-estreita-refino-espectral-gamma003.md)
- [Diário](diario_de_pesquisa/2026-12-17-C1-banda-estreita-refino-espectral-gamma003.md)
- [Verificador](verificadores/C1_banda_estreita_refino_espectral_gamma003.py)
- [Workflow](.github/workflows/C1-banda-estreita-refino-espectral-gamma003.yml)

## C1 — refinamento da transição entre componentes positivas (γ = 0,03) — CI 49799255691 aprovada; banda estreita sensível à resolução nas amplitudes intermediárias
- [Modelo e protocolo](modelo/C1-refino-transicao-componentes-gamma003.md)
- [Diário](diario_de_pesquisa/2026-12-17-C1-refino-transicao-componentes-gamma003.md)
- [Verificador](verificadores/C1_refino_transicao_componentes_gamma003.py)
- [Workflow](.github/workflows/C1-refino-transicao-componentes-gamma003.yml)

# Índice mestre — Espaço Nano-Oscilante

## 1. Fundamentos
Conceitos de relatividade geral, geometria diferencial, perturbações métricas, escalas e médias.

## 2. Modelo
Ansatz para a métrica, escolha de variáveis, equações de campo, condições de contorno e transição micro-macro.

## 3. Energia escura
Relação possível — ainda não demonstrada — com energia do vácuo, constante cosmológica e backreaction.

## 4. Literatura
Revisão crítica e rastreável de gravidade emergente, espuma quântica, médias cosmológicas e perturbações de alta frequência.

## 5. Efeitos locais
Possíveis assinaturas em tunelamento, nanocavidades ópticas e efeito Casimir, separando efeitos geométricos de efeitos materiais.

## 6. Diário de pesquisa
Registro cronológico de hipóteses, cálculos, decisões, testes, referências e resultados negativos.

## 7. Simulações
Experimentos numéricos reproduzíveis, com parâmetros, unidades, código e análise de convergência.

## 8. Verificadores
Testes simbólicos e numéricos de consistência, limites, dimensões, conservação e casos de controle.

## Etapas recentes

## C1 — auditoria do vale entre máximos locais (γ = 0,03) — CI 49796896261 aprovada; uma componente positiva na amplitude inferior e duas nas amplitudes superiores, separadas por vale μ = −0,03
- [Modelo](modelo/C1-vale-entre-picos-gamma003.md)
- [Diário](diario_de_pesquisa/2026-12-17-C1-vale-entre-picos-gamma003.md)
- [Verificador](verificadores/C1_vale_entre_picos_gamma003.py)
- [Workflow](.github/workflows/C1-vale-entre-picos-gamma003.yml)


## C1 — auditoria do pequeno expoente do segundo pico (γ = 0,03) — CI 49790646233 aprovada; onset dependente do limiar e divergência no limiar zero
- [Modelo e protocolo](modelo/C1-auditoria-limiar-pos-expoente-segundo-pico-gamma003.md)
- [Diário](diario_de_pesquisa/2026-12-17-C1-auditoria-limiar-pos-expoente-segundo-pico-gamma003.md)
- [Verificador](verificadores/C1_auditoria_limiar_pos_expoente_segundo_pico_gamma003.py)
- [Workflow](.github/workflows/C1-auditoria-limiar-pos-expoente-segundo-pico-gamma003.yml)

## C1 — varredura fina do onset do segundo pico (γ = 0,03) — CI aprovada; intervalo operacional (0,7120757324; 0,7120759277]
- [Modelo e protocolo](modelo/C1-varredura-fina-onset-segundo-pico-gamma003.md)
- [Diário](diario_de_pesquisa/2026-12-17-C1-varredura-fina-onset-segundo-pico-gamma003.md)
- [Verificador](verificadores/C1_varredura_fina_onset_segundo_pico_gamma003.py)
- [Workflow](.github/workflows/C1-varredura-fina-onset-segundo-pico-gamma003.yml)

### C1 — refinamento do limiar operacional do segundo pico (γ = 0,03) — CI aprovada; onset operacional delimitado em (0,7120757324; 0,7120772949]
- [Modelo e resultados](modelo/C1-refino-limiar-segundo-pico-gamma003.md)
- [Diário](diario_de_pesquisa/2026-12-17-C1-refino-limiar-segundo-pico-gamma003.md)
- [Verificador](verificadores/C1_refino_limiar_segundo_pico_gamma003.py)
- [Workflow](.github/workflows/C1-refino-limiar-segundo-pico-gamma003.yml)


### C1 — Floquet amortecido: rastreamento de máximos concorrentes
- [Rastreamento nas 13 amplitudes — protocolo e estado da CI](modelo/C1-rastreamento-picos-todas-amplitudes-gamma003.md)
- [Diário do rastreamento](diario_de_pesquisa/2026-12-17-C1-rastreamento-picos-todas-amplitudes-gamma003.md)
- [Verificador](verificadores/C1_rastreamento_picos_todas_amplitudes_gamma003.py)
- [Workflow](.github/workflows/C1-rastreamento-picos-todas-amplitudes-gamma003.yml)

## Etapa 307 — Auditoria dos gaps e escolhas adaptativas em s=21 (CI aprovada; 9.190 decisões; zero empates exatos)
- [Diário Etapa 307](diario_de_pesquisa/2026-12-16-etapa-307.md)
- [Fundamento — análise dos gaps e escolhas adaptativas](fundamentos/analise-gaps-escolhas-s21-etapa307.md)
- [Verificador — gaps e escolhas em s=21](verificadores/etapa307_gaps_escolhas_s21.py)
- [Workflow — CI Etapa 307](.github/workflows/etapa307.yml)

## Etapa 306 — Concordância dos mínimos e larguras adaptativas em s=21 (CI aprovada; 80/80 macrocélulas; mínimos baseline/instrumentação coincidentes)
- [Diário Etapa 306](diario_de_pesquisa/2026-12-16-etapa-306.md)
- [Fundamento — concordância dos mínimos e larguras adaptativas](fundamentos/concordancia-minimos-larguras-s21-etapa306.md)
- [Verificador — mínimo e larguras em s=21](verificadores/etapa306_minimo_e_larguras_s21.py)
- [Workflow — CI Etapa 306](.github/workflows/etapa306.yml)

## Etapa 305 — Diagnóstico de terminação da árvore adaptativa em s=21 (CI aprovada; 80/80 macrocélulas, 9.270 folhas certificadas, zero inconclusivas)
- [Diário Etapa 305](diario_de_pesquisa/2026-12-16-etapa-305.md)
- [Fundamentação — terminação da árvore adaptativa](fundamentos/diagnostico-terminacao-arvore-s21-etapa305.md)
- [Verificador — diagnóstico de terminação](verificadores/etapa305_diagnostico_terminacao_s21.py)
- [Workflow — CI Etapa 305](.github/workflows/etapa305.yml)

- [Etapa 304 — Sensibilidade à profundidade 11 em s=21, cinco fases (CI aprovada; 80/80 macrocélulas, zero inconclusivas; profundidade efetiva 10)](diario_de_pesquisa/2026-12-16-etapa-304.md)
- [Fundamento — sensibilidade à profundidade 11 em s=21](fundamentos/sensibilidade-profundidade11-s21-etapa304.md)
- [Verificador — sensibilidade à profundidade 11, cinco fases](verificadores/etapa304_profundidade11_cinco_fases_s21.py)
- [Workflow — CI da Etapa 304](.github/workflows/etapa304.yml)
- [Etapa 303 — Rastreamento adaptativo em s=21, fases 3–4 (CI aprovada; 32/32 macrocélulas, zero inconclusivas, profundidade 10)](diario_de_pesquisa/2026-12-16-etapa-303.md)
- [Fundamento — rastreamento adaptativo em s=21, fases 3 e 4](fundamentos/rastreamento-adaptativo-s21-etapa303-fases34.md)
- [Verificador — rastreamento em s=21, fases 3 e 4](verificadores/etapa303_rastreamento_s21_fases34.py)
- [Workflow — CI da Etapa 303](.github/workflows/etapa303.yml)
- [Etapa 302 — Rastreamento adaptativo em s=21, fases 0–2 (CI aprovada; 48/48 macrocélulas, zero inconclusivas, profundidade 10)](diario_de_pesquisa/2026-12-16-etapa-302.md)
- [Fundamento — rastreamento adaptativo em s=21](fundamentos/rastreamento-adaptativo-s21-etapa302.md)
- [Verificador — rastreamento em s=21](verificadores/etapa302_rastreamento_s21.py)
- [Workflow — CI da Etapa 302](.github/workflows/etapa302.yml)
- [Etapa 301 — Rastreamento adaptativo da fase 2 em s=20 (CI aprovada; profundidade real 9)](diario_de_pesquisa/2026-12-16-etapa-301.md)
- [Fundamento — rastreamento adaptativo da fase 2 em s=20](fundamentos/rastreamento-fase2-s20-etapa301.md)
- [Verificador — rastreamento da fase 2](verificadores/etapa301_rastreamento_fase2_s20.py)
- [Workflow — CI da Etapa 301](.github/workflows/etapa301.yml)
- [Etapa 300 — Rastreamento da árvore adaptativa em s=20 (CI aprovada; profundidade real 9, sem folhas inconclusivas)](diario_de_pesquisa/2026-12-16-etapa-300.md)
- [Fundamento — estrutura efetiva da árvore adaptativa em s=20](fundamentos/arvore-adaptativa-s20-etapa300.md)
- [Verificador — rastreamento da árvore adaptativa em s=20](verificadores/etapa300_rastreamento_arvore_s20.py)
- [Workflow — CI da Etapa 300](.github/workflows/etapa300.yml)
- [Etapa 299 — Auditoria das fases 0 e 1 em s=20, profundidade 10 (CI aprovada; ambas 16/16, zero inconclusivas; sem ganho frente à profundidade 9)](diario_de_pesquisa/2026-12-16-etapa-299.md)
- [Fundamento — comparação das fases 0 e 1 em s=20, profundidade 10](fundamentos/comparacao-fases01-s20-profundidade10-etapa299.md)
- [Verificador — fases 0 e 1 em s=20, profundidade 10](verificadores/etapa299_fases01_escala20_profundidade10.py)
- [Etapa 298 — Comparação das cinco fases em s=20, profundidade 9 (CI aprovada; todas 16/16, zero inconclusivas)](diario_de_pesquisa/2026-12-16-etapa-298.md)
- [Fundamento — comparação das cinco fases em s=20, profundidade 9](fundamentos/comparacao-cinco-fases-s20-profundidade9-etapa298.md)
- [Verificador — cinco fases em s=20, profundidade 9](verificadores/etapa298_fases_escala20_profundidade9.py)
- [Etapa 297 — Comparação das cinco fases em s=19, profundidade 9 (CI aprovada; todas 16/16, zero inconclusivas)](diario_de_pesquisa/2026-12-16-etapa-297.md)
- [Fundamento — comparação das cinco fases em s=19, profundidade 9](fundamentos/comparacao-cinco-fases-s19-profundidade9-etapa297.md)
- [Verificador — cinco fases em s=19, profundidade 9](verificadores/etapa297_fases_escala19_profundidade9.py)
- [Etapa 296 — Cobertura integral em s=19, fase 4, profundidade 9 (CI aprovada; 16/16, zero inconclusivas)](diario_de_pesquisa/2026-12-16-etapa-296.md)
- [Fundamento — certificação intervalar em s=19](fundamentos/escala19-fase4-profundidade9-etapa296.md)
- [Verificador — s=19, fase 4, profundidade 9](verificadores/etapa296_escala19_fase4_profundidade9.py)
- [Etapa 295 — Comparação das cinco fases em s=18, profundidade 9 (CI aprovada; todas 16/16)](diario_de_pesquisa/2026-12-16-etapa-295.md)
- [Fundamento — comparação das cinco fases em s=18, profundidade 9](fundamentos/comparacao-cinco-fases-s18-profundidade9-etapa295.md)
- [Verificador — cinco fases em s=18, profundidade 9](verificadores/etapa295_fases_escala18_profundidade9.py)
- [Etapa 294 — Certificação integral em s=18, fase 3, profundidade 9 (CI aprovada; 16/16, zero inconclusivas)](diario_de_pesquisa/2026-12-16-etapa-294.md)
- [Fundamento — certificação em s=18, fase 3, profundidade 9](fundamentos/escala18-fase3-profundidade9-etapa294.md)
- [Verificador — s=18, profundidade 9](verificadores/etapa294_profundidade9_escala18.py)
- [Etapa 293 — Profundidade 8 em s=18, fase 3 (CI aprovada; cobertura 15/16, 8 inconclusivas)](diario_de_pesquisa/2026-12-16-etapa-293.md)
- [Fundamento — s=18, fase 3, profundidade 8](fundamentos/escala18-fase3-profundidade8-etapa293.md)
- [Verificador — s=18, profundidade 8](verificadores/etapa293_profundidade8_escala18.py)
- [Etapa 292 — Certificação integral em s=17, fase 3, profundidade 8 (CI aprovada; cobertura 16/16)](diario_de_pesquisa/2026-12-16-etapa-292.md)
- [Fundamento — certificação em s=17 na profundidade 8](fundamentos/escala17-fase3-profundidade8-etapa292.md)
- [Verificador — s=17, fase 3, profundidade 8](verificadores/etapa292_profundidade8_escala17.py)
- [Etapa 291 — Escala s=17, fase 3, profundidade 7 (CI aprovada; cobertura 13/16)](diario_de_pesquisa/2026-12-16-etapa-291.md)
- [Fundamento — escala s=17, fase 3, profundidade 7](fundamentos/escala17-fase3-profundidade7-etapa291.md)
- [Verificador — escala s=17, fase 3](verificadores/etapa291_escala17_fase3.py)
- [Etapa 290 — Escala s=18, fase 3, profundidade 7 (CI aprovada; cobertura 9/16)](diario_de_pesquisa/2026-12-16-etapa-290.md)
- [Fundamento — escala s=18 na fase 3 e profundidade 7](fundamentos/escala18-fase3-profundidade7-etapa290.md)
- [Verificador — escala s=18, fase 3](verificadores/etapa290_escala18_fase3.py)
- [Etapa 289 — Profundidade 7 em s=16: certificação integral nas fases 1 e 3](diario_de_pesquisa/2026-12-16-etapa-289.md)
- [Fundamento — certificação integral em s=16 na profundidade 7](fundamentos/certificacao-integral-s16-profundidade7-etapa289.md)
- [Verificador — profundidade 7 em s=16, fases 1 e 3](verificadores/etapa289_profundidade7_escala16.py)
- [Etapa 288 — Sensibilidade à profundidade 6 na escala s=16 (CI aprovada; cobertura 10–11/16)](diario_de_pesquisa/2026-12-16-etapa-288.md)
- [Fundamento — sensibilidade à profundidade 6 em s=16](fundamentos/sensibilidade-profundidade6-escala16-etapa288.md)
- [Verificador — cinco fases na profundidade 6 em s=16](verificadores/etapa288_profundidade6_escala16.py)
- [Etapa 287 — Comparação das cinco fases cíclicas na escala s=16 (CI aprovada; cobertura 8–9/16)](diario_de_pesquisa/2026-12-16-etapa-287.md)
- [Fundamento — comparação das cinco fases na escala s=16](fundamentos/comparacao-cinco-fases-escala16-etapa287.md)
- [Verificador — cinco fases cíclicas na escala s=16](verificadores/etapa287_fases_escala16.py)
- [Etapa 286 — Comparação das cinco fases cíclicas na escala s=8 (CI aprovada; todas cobrem 16/16)](diario_de_pesquisa/2026-12-16-etapa-286.md)
- [Fundamento — comparação das cinco fases na escala s=8](fundamentos/comparacao-cinco-fases-escala8-etapa286.md)
- [Verificador — cinco fases cíclicas na escala s=8](verificadores/etapa286_fases_escala8.py)
- [Etapa 285 — Comparação das cinco fases cíclicas em profundidade 5 (CI aprovada; todas cobrem 16/16)](diario_de_pesquisa/2026-12-16-etapa-285.md)
- [Fundamento — comparação das cinco fases em profundidade 5](fundamentos/comparacao-cinco-fases-profundidade5-etapa285.md)
- [Verificador — cinco fases cíclicas em profundidade 5](verificadores/etapa285_fases_profundidade5.py)
- [Etapa 290 — Escala s=18, fase 3, profundidade 7 (CI aprovada; cobertura 9/16)](diario_de_pesquisa/2026-12-16-etapa-290.md)
- [Fundamento — escala s=18 na fase 3 e profundidade 7](fundamentos/escala18-fase3-profundidade7-etapa290.md)
- [Verificador — escala s=18, fase 3](verificadores/etapa290_escala18_fase3.py)
- [Etapa 289 — Profundidade 7 em s=16: certificação integral nas fases 1 e 3](diario_de_pesquisa/2026-12-16-etapa-289.md)
- [Fundamento — certificação integral em s=16 na profundidade 7](fundamentos/certificacao-integral-s16-profundidade7-etapa289.md)
- [Verificador — profundidade 7 em s=16, fases 1 e 3](verificadores/etapa289_profundidade7_escala16.py)
- [Etapa 288 — Sensibilidade à profundidade 6 na escala s=16 (CI aprovada; cobertura 10–11/16)](diario_de_pesquisa/2026-12-16-etapa-288.md)
- [Fundamento — sensibilidade à profundidade 6 em s=16](fundamentos/sensibilidade-profundidade6-escala16-etapa288.md)
- [Verificador — cinco fases na profundidade 6 em s=16](verificadores/etapa288_profundidade6_escala16.py)
- [Etapa 287 — Comparação das cinco fases cíclicas na escala s=16 (CI aprovada; cobertura 8–9/16)](diario_de_pesquisa/2026-12-16-etapa-287.md)
- [Fundamento — comparação das cinco fases na escala s=16](fundamentos/comparacao-cinco-fases-escala16-etapa287.md)
- [Verificador — cinco fases cíclicas na escala s=16](verificadores/etapa287_fases_escala16.py)
- [Etapa 286 — Comparação das cinco fases cíclicas na escala s=8 (CI aprovada; todas cobrem 16/16)](diario_de_pesquisa/2026-12-16-etapa-286.md)
- [Fundamento — comparação das cinco fases na escala s=8](fundamentos/comparacao-cinco-fases-escala8-etapa286.md)
- [Verificador — cinco fases cíclicas na escala s=8](verificadores/etapa286_fases_escala8.py)
- [Etapa 285 — Comparação das cinco fases cíclicas em profundidade 5 (CI aprovada; todas cobrem 16/16)](diario_de_pesquisa/2026-12-16-etapa-285.md)
- [Fundamento — comparação das cinco fases em profundidade 5](fundamentos/comparacao-cinco-fases-profundidade5-etapa285.md)
- [Verificador — cinco fases cíclicas em profundidade 5](verificadores/etapa285_fases_profundidade5.py)
- [Etapa 289 — Profundidade 7 em s=16: certificação integral nas fases 1 e 3](diario_de_pesquisa/2026-12-16-etapa-289.md)
- [Fundamento — certificação integral em s=16 na profundidade 7](fundamentos/certificacao-integral-s16-profundidade7-etapa289.md)
- [Verificador — profundidade 7 em s=16, fases 1 e 3](verificadores/etapa289_profundidade7_escala16.py)
- [Etapa 288 — Sensibilidade à profundidade 6 na escala s=16 (CI aprovada; cobertura 10–11/16)](diario_de_pesquisa/2026-12-16-etapa-288.md)
- [Fundamento — sensibilidade à profundidade 6 em s=16](fundamentos/sensibilidade-profundidade6-escala16-etapa288.md)
- [Verificador — cinco fases na profundidade 6 em s=16](verificadores/etapa288_profundidade6_escala16.py)
- [Etapa 287 — Comparação das cinco fases cíclicas na escala s=16 (CI aprovada; cobertura 8–9/16)](diario_de_pesquisa/2026-12-16-etapa-287.md)
- [Fundamento — comparação das cinco fases na escala s=16](fundamentos/comparacao-cinco-fases-escala16-etapa287.md)
- [Verificador — cinco fases cíclicas na escala s=16](verificadores/etapa287_fases_escala16.py)
- [Etapa 286 — Comparação das cinco fases cíclicas na escala s=8 (CI aprovada; todas cobrem 16/16)](diario_de_pesquisa/2026-12-16-etapa-286.md)
- [Fundamento — comparação das cinco fases na escala s=8](fundamentos/comparacao-cinco-fases-escala8-etapa286.md)
- [Verificador — cinco fases cíclicas na escala s=8](verificadores/etapa286_fases_escala8.py)
- [Etapa 285 — Comparação das cinco fases cíclicas em profundidade 5 (CI aprovada; todas cobrem 16/16)](diario_de_pesquisa/2026-12-16-etapa-285.md)
- [Fundamento — comparação das cinco fases em profundidade 5](fundamentos/comparacao-cinco-fases-profundidade5-etapa285.md)
- [Verificador — cinco fases cíclicas em profundidade 5](verificadores/etapa285_fases_profundidade5.py)
- [Etapa 288 — Sensibilidade à profundidade 6 na escala s=16 (CI aprovada; cobertura 10–11/16)](diario_de_pesquisa/2026-12-16-etapa-288.md)
- [Fundamento — sensibilidade à profundidade 6 em s=16](fundamentos/sensibilidade-profundidade6-escala16-etapa288.md)
- [Verificador — cinco fases na profundidade 6 em s=16](verificadores/etapa288_profundidade6_escala16.py)
- [Etapa 287 — Comparação das cinco fases cíclicas na escala s=16 (CI aprovada; cobertura 8–9/16)](diario_de_pesquisa/2026-12-16-etapa-287.md)
- [Fundamento — comparação das cinco fases na escala s=16](fundamentos/comparacao-cinco-fases-escala16-etapa287.md)
- [Verificador — cinco fases cíclicas na escala s=16](verificadores/etapa287_fases_escala16.py)
- [Etapa 286 — Comparação das cinco fases cíclicas na escala s=8 (CI aprovada; todas cobrem 16/16)](diario_de_pesquisa/2026-12-16-etapa-286.md)
- [Fundamento — comparação das cinco fases na escala s=8](fundamentos/comparacao-cinco-fases-escala8-etapa286.md)
- [Verificador — cinco fases cíclicas na escala s=8](verificadores/etapa286_fases_escala8.py)
- [Etapa 285 — Comparação das cinco fases cíclicas em profundidade 5 (CI aprovada; todas cobrem 16/16)](diario_de_pesquisa/2026-12-16-etapa-285.md)
- [Fundamento — comparação das cinco fases em profundidade 5](fundamentos/comparacao-cinco-fases-profundidade5-etapa285.md)
- [Verificador — cinco fases cíclicas em profundidade 5](verificadores/etapa285_fases_profundidade5.py)
- [Etapa 287 — Comparação das cinco fases cíclicas na escala s=16 (CI aprovada; cobertura 8–9/16)](diario_de_pesquisa/2026-12-16-etapa-287.md)
- [Fundamento — comparação das cinco fases na escala s=16](fundamentos/comparacao-cinco-fases-escala16-etapa287.md)
- [Verificador — cinco fases cíclicas na escala s=16](verificadores/etapa287_fases_escala16.py)
- [Etapa 286 — Comparação das cinco fases cíclicas na escala s=8 (CI aprovada; todas cobrem 16/16)](diario_de_pesquisa/2026-12-16-etapa-286.md)
- [Fundamento — comparação das cinco fases na escala s=8](fundamentos/comparacao-cinco-fases-escala8-etapa286.md)
- [Verificador — cinco fases cíclicas na escala s=8](verificadores/etapa286_fases_escala8.py)
- [Etapa 285 — Comparação das cinco fases cíclicas em profundidade 5 (CI aprovada; todas cobrem 16/16)](diario_de_pesquisa/2026-12-16-etapa-285.md)
- [Fundamento — comparação das cinco fases em profundidade 5](fundamentos/comparacao-cinco-fases-profundidade5-etapa285.md)
- [Verificador — cinco fases cíclicas em profundidade 5](verificadores/etapa285_fases_profundidade5.py)
- [Etapa 286 — Comparação das cinco fases cíclicas na escala s=8 (CI aprovada; todas cobrem 16/16)](diario_de_pesquisa/2026-12-16-etapa-286.md)
- [Fundamento — comparação das cinco fases na escala s=8](fundamentos/comparacao-cinco-fases-escala8-etapa286.md)
- [Verificador — cinco fases cíclicas na escala s=8](verificadores/etapa286_fases_escala8.py)
- [Etapa 285 — Comparação das cinco fases cíclicas em profundidade 5 (CI aprovada; todas cobrem 16/16)](diario_de_pesquisa/2026-12-16-etapa-285.md)
- [Fundamento — comparação das cinco fases em profundidade 5](fundamentos/comparacao-cinco-fases-profundidade5-etapa285.md)
- [Verificador — cinco fases cíclicas em profundidade 5](verificadores/etapa285_fases_profundidade5.py)
- [Etapa 285 — Comparação das cinco fases cíclicas em profundidade 5 (CI aprovada; todas cobrem 16/16)](diario_de_pesquisa/2026-12-16-etapa-285.md)
- [Fundamento — comparação das cinco fases em profundidade 5](fundamentos/comparacao-cinco-fases-profundidade5-etapa285.md)
- [Verificador — cinco fases cíclicas em profundidade 5](verificadores/etapa285_fases_profundidade5.py)
- [Etapa 284 — Sensibilidade da fase cíclica à profundidade (CI aprovada; fase depende do critério e da profundidade)](diario_de_pesquisa/2026-12-16-etapa-284.md)
- [Fundamento — sensibilidade da fase à profundidade](fundamentos/sensibilidade-fase-profundidade-etapa284.md)
- [Verificador — comparação fases 0 e 1 em profundidades 3, 4 e 5](verificadores/etapa284_sensibilidade_profundidade.py)
- [Etapa 283 — Robustez à fase da seleção cíclica k=3 (CI aprovada; fase 1 cobre 14/16)](diario_de_pesquisa/2026-12-16-etapa-283.md)
- [Fundamento — robustez da fase cíclica](fundamentos/robustez-fase-ciclica-etapa283.md)
- [Verificador — comparação das cinco fases cíclicas](verificadores/etapa283_fase_ciclica.py)
- [Etapa 282 — Triagem adaptativa sob orçamento de candidatas (CI aprovada; k=3 cobre 13/16)](diario_de_pesquisa/2026-12-16-etapa-282.md)
- [Fundamento — orçamento de candidatas adaptativas](fundamentos/orcamento-candidatas-adaptativas-etapa282.md)
- [Verificador — triagem k=2, k=3 e k=5](verificadores/etapa282_orcamento_candidatas.py)
- [Etapa 281 — Reutilização de avaliações na bisseção adaptativa (CI aprovada; 216 chamadas evitadas)](diario_de_pesquisa/2026-12-16-etapa-281.md)
- [Fundamento — cache de avaliações da bisseção adaptativa](fundamentos/cache-bissecao-adaptativa-etapa281.md)
- [Verificador — comparação com e sem cache](verificadores/etapa281_cache_bissecao.py)
- [Etapa 280 — Custo operacional das estratégias de bisseção (CI aprovada; adaptativa 14/16, 1.312 chamadas)](diario_de_pesquisa/2026-12-16-etapa-280.md)
- [Fundamento — custo operacional das bisseções](fundamentos/custo-operacional-bissecao-etapa280.md)
- [Verificador — chamadas ao certificador e tempo](verificadores/etapa280_custo_bissecao.py)
- [Etapa 279 — Bisseção adaptativa guiada pela folga de Gershgorin (CI aprovada: 14/16 macrocélulas)](diario_de_pesquisa/2026-12-16-etapa-279.md)
- [Fundamento — bisseção adaptativa Gershgorin](fundamentos/bissecao-adaptativa-gershgorin-etapa279.md)
- [Verificador — bisseção adaptativa](verificadores/etapa279_bissecao_adaptativa.py)
- [Etapa 278 — Sensibilidade das ordens candidatas à profundidade](diario_de_pesquisa/2026-12-16-etapa-278.md)
- [Fundamento — sensibilidade à profundidade das ordens](fundamentos/sensibilidade-profundidade-ordens-etapa278.md)
- [Verificador — comparação em profundidade 7](verificadores/etapa278_estabilidade_profundidade.py)
- [Etapa 277 — Refinamento comparativo das ordens candidatas](diario_de_pesquisa/2026-12-16-etapa-277.md)
- [Fundamento — refinamento das ordens de bisseção](fundamentos/refinamento-ordens-bissecao-etapa277.md)
- [Verificador — refinamento das ordens 23401 e 34012](verificadores/etapa277_refinamento_ordens.py)
- [Etapa 276 — Triagem limitada da ordem de bisseção](diario_de_pesquisa/2026-12-16-etapa-276.md)
- [Fundamento — triagem limitada da ordem de bisseção](fundamentos/triagem-limitada-ordem-bissecao-etapa276.md)
- [Verificador — triagem das cinco ordens cíclicas](verificadores/etapa276_triagem_bissecao.py)
- [Etapa 275 — Sensibilidade à ordem de bisseção](diario_de_pesquisa/2026-12-16-etapa-275.md)
- [Fundamento — sensibilidade à ordem de bisseção](fundamentos/sensibilidade-ordem-bissecao-etapa275.md)
- [Verificador — ordens de bisseção em cinco dimensões](verificadores/etapa275_ordem_bissecao.py)
- [Etapa 274 — Subdivisão adaptativa conjunta tempo–amplitudes](diario_de_pesquisa/2026-12-16-etapa-274.md)
- [Fundamento — subdivisão adaptativa conjunta](fundamentos/subdivisao-conjunta-tempo-amplitudes-etapa274.md)
- [Verificador — cobertura conjunta em cinco dimensões](verificadores/etapa274_cobertura_conjunta.py)
- [Etapa 273 — Cobertura adaptativa no espaço de amplitudes (CI aprovada: 16/16 células para s=8)](diario_de_pesquisa/2026-12-16-etapa-273.md)
- [Fundamento — cobertura adaptativa de amplitudes](fundamentos/cobertura-adaptativa-amplitudes-etapa273.md)
- [Verificador — cobertura Arb em quatro amplitudes](verificadores/etapa273_cobertura_amplitudes.py)
- [Etapa 272 — Busca de ordenamento para LDL intervalar](diario_de_pesquisa/2026-12-16-etapa-272.md)
- [Fundamento — busca de ordenamento LDL](fundamentos/busca-ordenamento-ldlt-etapa272.md)
- [Verificador — permutações LDL](verificadores/etapa272_permutacao_ldlt.py)
- [Etapa 271 — Fatoração intervalar LDL^T](diario_de_pesquisa/2026-12-16-etapa-271.md)
- [Fundamento — fatoração LDL intervalar](fundamentos/fatoracao-ldlt-intervalar-etapa271.md)
- [Verificador — comparação Gershgorin e LDL](verificadores/etapa271_ldlt_intervalar.py)
- [Etapa 270 — Fronteira de amplitudes e cobertura adaptativa](diario_de_pesquisa/2026-12-16-etapa-270.md)
- [Fundamento — fronteira de amplitudes e cobertura adaptativa](fundamentos/fronteira-amplitudes-cobertura-adaptativa-etapa270.md)
- [Verificador — varredura Arb e subdivisão adaptativa](verificadores/etapa270_fronteira_amplitudes_arb.py)
- [Etapa 269 — Robustez do certificado Arb](diario_de_pesquisa/2026-12-16-etapa-269.md)
- [Fundamento — robustez do certificado Arb](fundamentos/robustez-certificado-arb-etapa269.md)
- [Verificador — precisão, subdivisão e amplitudes](verificadores/etapa269_robustez_arb.py)
- [Etapa 268 — Auditoria independente com Arb](diario_de_pesquisa/2026-12-16-etapa-268.md)
- [Fundamento — auditoria independente Arb](fundamentos/auditoria-independente-arb-etapa268.md)
- [Verificador — python-flint/Arb](verificadores/etapa268_auditoria_arb.py)
- [Etapa 267 — Cobertura temporal intervalar](diario_de_pesquisa/2026-12-16-etapa-267.md)
- [Fundamento — cobertura temporal intervalar](fundamentos/cobertura-temporal-intervalar-etapa267.md)
- [Verificador — cobertura temporal](verificadores/etapa267_cobertura_temporal.py)
- [Etapa 266 — Cotas de Gershgorin intervalares](diario_de_pesquisa/2026-12-16-etapa-266.md)
- [Fundamento — cotas de Gershgorin intervalares](fundamentos/gershgorin-intervalar-etapa266.md)
- [Verificador — Gershgorin intervalar](verificadores/etapa266_gershgorin_intervalar.py)
- [Etapa 265 — Diagnóstico de subdivisão intervalar e Gershgorin](diario_de_pesquisa/2026-12-16-etapa-265.md)
- [Fundamento — diagnóstico de subdivisão intervalar](fundamentos/diagnostico-subdivisao-intervalar-etapa265.md)
- [Etapa 264 — Enclosure intervalar da Hessiana truncada](diario_de_pesquisa/2026-12-16-etapa-264.md)
- [Fundamento — enclosure intervalar da Hessiana](fundamentos/enclosure-hessiana-intervalar-etapa264.md)
- [Etapa 263 — Auditoria de consistência do fundo escalar](diario_de_pesquisa/2026-12-16-etapa-263.md)
- [Fundamento — auditoria de consistência do fundo escalar](fundamentos/auditoria-consistencia-fundo-escalar-etapa263.md)
- [Etapa 262 — Enclosures intervalares do fundo FLRW](diario_de_pesquisa/2026-12-16-etapa-262.md)
- [Fundamento — enclosures intervalares do fundo](fundamentos/enclosures-intervalares-fundo-etapa262.md)
- [Etapa 261 — Auditoria temporal do cubo de amplitudes](diario_de_pesquisa/2026-12-16-etapa-261.md)
- [Fundamento — auditoria temporal da Hessiana](fundamentos/auditoria-temporal-hessiana-etapa261.md)
- [Etapa 260 — Certificação algébrica exata da Hessiana, revalidada](diario_de_pesquisa/2026-12-16-etapa-260.md)
- [Fundamento — certificado algébrico da Hessiana](fundamentos/certificacao-algebrica-hessiana-etapa260.md)
- [Etapa 259 — Decomposição polinomial e cota espectral da Hessiana](diario_de_pesquisa/2026-12-16-etapa-259.md)
- [Fundamento — decomposição polinomial da Hessiana](fundamentos/decomposicao-polinomial-hessiana-etapa259.md)
- [Etapa 258 — Hessiana truncada com amplitudes independentes](diario_de_pesquisa/2026-12-16-etapa-258.md)
- [Fundamento — Hessiana com amplitudes independentes](fundamentos/hessiana-amplitudes-independentes-etapa258.md)
- [Etapa 257 — Mapa conjunto tempo–amplitude da Hessiana truncada](diario_de_pesquisa/2026-12-16-etapa-257.md)
- [Fundamento — mapa tempo–amplitude da Hessiana](fundamentos/mapa-tempo-amplitude-hessiana-etapa257.md)
- [Etapa 256 — Evolução temporal da Hessiana truncada QQQ + hQQ](diario_de_pesquisa/2026-12-16-etapa-256.md)
- [Fundamento — evolução temporal da Hessiana](fundamentos/evolucao-temporal-hessiana-etapa256.md)
- [Etapa 255 — Auditoria da dependência em polarização TT](diario_de_pesquisa/2026-12-16-etapa-255.md)
- [Fundamento — auditoria das polarizações TT](fundamentos/auditoria-polarizacao-TT-etapa255.md)
- [Etapa 254 — Avaliação numérica da Hessiana truncada QQQ + hQQ](diario_de_pesquisa/2026-12-16-etapa-254.md)
- [Fundamento — avaliação da Hessiana interagente na tríade de 90°](fundamentos/avaliacao-hessiana-truncada-QQQ-hQQ-etapa254.md)
- [Etapa 253 — Hessiana interagente na tríade QQQ + hQQ](diario_de_pesquisa/2026-12-16-etapa-253.md)
- [Fundamento — truncagem comum e Hessiana interagente](fundamentos/hessiana-interagente-triade-QQQ-hQQ-etapa253.md)
- [Etapa 252 — Base quadrática comum escalar–tensorial](diario_de_pesquisa/2026-12-16-etapa-252.md)
- [Fundamento — ação quadrática comum Q–h](fundamentos/base-quadratica-comum-Q-h-etapa252.md)
- [Etapa 251 — Auditoria retroativa do pullback tensor–escalar](diario_de_pesquisa/2026-12-16-etapa-251.md)
- [Fundamento — correção funcional e impacto no resíduo](fundamentos/auditoria-retroativa-pullback-tensor-escalar-etapa251.md)
- [Etapa 250 — Restauração do funcional tensor–escalar](diario_de_pesquisa/2026-12-16-etapa-250.md)
- [Fundamento — variação conjunta e Hessiano modal](fundamentos/restauracao-funcional-tensor-escalar-etapa250.md)
- [Etapa 249 — Reconstrução funcional condicional do resíduo](diario_de_pesquisa/2026-12-16-etapa-249.md)
- [Fundamento — funcional candidato e medida temporal](fundamentos/reconstrucao-funcional-condicional-etapa249.md)
- [Etapa 248 — Substituição do fundo no resíduo on-shell](diario_de_pesquisa/2026-12-16-etapa-248.md)
- [Fundamento — substituição do fundo e resto on-shell](fundamentos/substituicao-fundo-residuo-onshell-etapa248.md)
- [Etapa 247 — Decomposição EOM e auditoria de fronteira](diario_de_pesquisa/2026-12-16-etapa-247.md)
- [Fundamento — decomposição EOM e fronteira ponderada](fundamentos/decomposicao-EOM-fronteira-etapa247.md)
- [Etapa 246 — Resíduo geométrico–variacional completo em 90° e 45°](diario_de_pesquisa/2026-12-16-etapa-246.md)
- [Fundamento — resíduo geométrico–variacional](fundamentos/residuo-geom-variacional-etapa246.md)
- [Etapa 245 — Coeficientes geométricos explícitos dos canais TT](diario_de_pesquisa/2026-12-16-etapa-245.md)
- [Fundamento — coeficientes explícitos dos canais TT](fundamentos/canais-TT-coeficientes-explicitos-etapa245.md)
- [Etapa 244 — Pullback variacional do funcional hQQ](diario_de_pesquisa/2026-12-16-etapa-244.md)
- [Fundamento — pullback variacional do funcional hQQ](fundamentos/pullback-funcional-hQQ-etapa244.md)
- [Etapa 243 — Separação dos espaços de jatos A–B](diario_de_pesquisa/2026-12-16-etapa-243.md)
- [Fundamento — separação dos espaços de jatos A–B](fundamentos/separacao-espacos-jatos-A-B-etapa243.md)
- [Etapa 242 — Livro modal comum dos blocos geométricos e variacionais](diario_de_pesquisa/2026-12-16-etapa-242.md)
- [Fundamento — livro modal comum](fundamentos/livro-modal-comum-etapa242.md)
- [Etapa 241 — Auditoria modal pareada: Lie do shift e matéria–shift](diario_de_pesquisa/2026-12-16-etapa-241.md)
- [Fundamento — auditoria modal Lie e matéria–shift](fundamentos/auditoria-modal-lie-materia-shift-etapa241.md)
- [Etapa 240 — Ponte de normalização covariante–modal](diario_de_pesquisa/2026-12-16-etapa-240.md)
- [Fundamento — ponte de normalização covariante–modal](fundamentos/ponte-normalizacao-covariante-modal-etapa240.md)
- [Etapa 239 — Comparação da fonte geométrica e variacional](diario_de_pesquisa/2026-12-16-etapa-239.md)
- [Fundamento — comparação da fonte geométrica e variacional](fundamentos/comparacao-fonte-geom-variacional-etapa239.md)
- [Etapa 238 — Soma dos ordenamentos do kernel TT](diario_de_pesquisa/2026-12-16-etapa-238.md)
- [Fundamento — soma do kernel TT](fundamentos/soma-kernel-TT-ordenamentos-etapa238.md)
- [Etapa 237 — Projeção TT dos canais ressonantes de Fourier](diario_de_pesquisa/2026-12-16-etapa-237.md)
- [Etapa 237 — Projeção TT dos canais ressonantes de Fourier](diario_de_pesquisa/2026-12-16-etapa-237.md)
- [Fundamento — projeção TT dos canais de Fourier](fundamentos/projecao-TT-canais-fourier-etapa237.md)
- [Etapa 236 — Classificação algébrica das ressonâncias de Fourier](diario_de_pesquisa/2026-12-16-etapa-236.md)
- [Fundamento — ressonâncias de pares de modos](fundamentos/ressonancias-pares-modos-fourier-etapa236.md)
- [Etapa 235 — Classificação de degenerescências na soma de Fourier](diario_de_pesquisa/2026-12-16-etapa-235.md)
- [Fundamento — classificação de degenerescências de Fourier](fundamentos/classificacao-degenerescencias-fourier-etapa235.md)
- [Etapa 234 — Contagem de tríades de Fourier e multiplicidades](diario_de_pesquisa/2026-12-16-etapa-234.md)
- [Fundamento — contagem de tríades e multiplicidades](fundamentos/contagem-triades-fourier-etapa234.md)
- [Etapa 233 — Realidade de Fourier e pullback em coordenadas reais](diario_de_pesquisa/2026-12-15-etapa-233.md)
- [Fundamento — realidade de Fourier e variação real](fundamentos/realidade-fourier-pullback-etapa233.md)
- [Etapa 232 — Redução pelas restrições e regra da cadeia funcional](diario_de_pesquisa/2026-12-16-etapa-232.md)
- [Fundamento — redução das restrições e regra da cadeia](fundamentos/reducao-restricoes-regra-cadeia-B-etapa232.md)
- [Etapa 231 — Variação independente de lapse e shift no canal B](diario_de_pesquisa/2026-12-15-etapa-231.md)
- [Fundamento — variação independente de lapse e shift](fundamentos/variacao-independente-lapse-shift-B-etapa231.md)
- [Etapa 230 — Reconstrução variacional do funcional temporal B](diario_de_pesquisa/2026-12-15-etapa-230.md)
- [Fundamento — funcional temporal B](fundamentos/funcional-temporal-B-etapa230.md)
- [Etapa 229 — Livro de compatibilidade dos blocos A e B](diario_de_pesquisa/2026-12-15-etapa-229.md)
- [Fundamento — compatibilidade formal dos blocos A e B](fundamentos/compatibilidade-blocos-A-B-etapa229.md)
- [Etapa 228 — Decomposição variacional do canal EOM associado ao shift](diario_de_pesquisa/2026-12-15-etapa-228.md)
- [Fundamento — decomposição variacional do canal shift](fundamentos/decomposicao-variacional-canal-shift-etapa228.md)
- [Etapa 227 — Identidade funcional de Euler–Lagrange para resíduos EOM](diario_de_pesquisa/2026-12-15-etapa-227.md)
- [Fundamento — identidade funcional de Euler–Lagrange](fundamentos/identidade-funcional-euler-lagrange-etapa227.md)
- [Etapa 226 — Redução do resíduo estático pelas equações de fundo](diario_de_pesquisa/2026-12-15-etapa-226.md)
- [Fundamento — redução do resíduo pelas equações de fundo](fundamentos/reducao-equacoes-fundo-residuo-A-etapa226.md)
- [Etapa 225 — Auditoria off-shell do bloco estático A](diario_de_pesquisa/2026-12-15-etapa-225.md)
- [Fundamento — bloco estático A off-shell](fundamentos/bloco-estatico-A-off-shell-etapa225.md)
- [Etapa 224 — Identidade off-shell completa de B na tríade de Fourier](diario_de_pesquisa/2026-12-15-etapa-224.md)
- [Fundamento — identidade off-shell de B na tríade](fundamentos/identidade-off-shell-B-triade-etapa224.md)
- [Etapa 223 — Auditoria off-shell/on-shell da derivada temporal de B](diario_de_pesquisa/2026-12-15-etapa-223.md)
- [Fundamento — auditoria off-shell de B](fundamentos/auditoria-off-shell-B-etapa223.md)
- [Etapa 222 — Decomposição analítica do resíduo ADM–ação e termo de fronteira](diario_de_pesquisa/2026-12-15-etapa-222.md)
- [Fundamento — decomposição do resíduo e integração por partes](fundamentos/decomposicao-residuo-fronteira-etapa222.md)
- [Etapa 221 — Convergência temporal do resíduo ADM–ação](diario_de_pesquisa/2026-12-15-etapa-221.md)
- [Fundamento — convergência temporal do resíduo](fundamentos/convergencia-temporal-residuo-etapa221.md)
- [Etapa 220 — Resíduo das EOM e restrições lineares](diario_de_pesquisa/2026-12-15-etapa-220.md)
- [Fundamento — auditoria de EOM e restrições](fundamentos/residuo-EOM-restricoes-etapa220.md)
- [Etapa 219 — Auditoria temporal independente do coeficiente B](diario_de_pesquisa/2026-12-15-etapa-219.md)
- [Fundamento — variação temporal e fronteira de B](fundamentos/auditoria-temporal-B-etapa219.md)
- [Etapa 218 — Derivada funcional espacial independente](diario_de_pesquisa/2026-12-15-etapa-218.md)
- [Fundamento — derivada de Euler–Lagrange espacial](fundamentos/derivada-funcional-espacial-etapa218.md)
- [Etapa 217 — Confronto pareado dos blocos ADM–ação](diario_de_pesquisa/2026-12-15-etapa-217.md)
- [Fundamento — confronto funcional por blocos](fundamentos/confronto-pareado-ADM-acao-etapa217.md)
- [Etapa 216 — Orçamento termo a termo do resíduo ADM–ação](diario_de_pesquisa/2026-12-15-etapa-216.md)
- [Fundamento — orçamento dos kernels geométricos e variacionais](fundamentos/orcamento-termo-a-termo-etapa216.md)
- [Etapa 215 — Derivada analítica de B e resíduo ADM–ação](diario_de_pesquisa/2026-12-15-etapa-215.md)
- [Fundamento — derivada analítica do coeficiente B](fundamentos/derivada-analitica-B-etapa215.md)
- [Etapa 214 — Kernels explícitos de Fourier ADM versus ação](diario_de_pesquisa/2026-12-15-etapa-214.md)
- [Fundamento — reconstrução dos kernels de Fourier](fundamentos/kernels-Fourier-ADM-acao-etapa214.md)
- [Etapa 213 — Diagnóstico por blocos da discrepância ADM–ação](diario_de_pesquisa/2026-12-15-etapa-213.md)
- [Fundamento — diagnóstico da discrepância não direta](fundamentos/diagnostico-discrepancia-ADM-acao-etapa213.md)
- [Etapa 212 — Comparação modo a modo entre fonte ADM e ação cúbica](diario_de_pesquisa/2026-12-15-etapa-212.md)
- [Fundamento — comparação da fonte geométrica e variacional](fundamentos/comparacao-fonte-ADM-acao-etapa212.md)
- [Etapa 211 — Auditoria termo a termo e fechamento da fonte ADM TT](diario_de_pesquisa/2026-12-15-etapa-211.md)
- [Fundamento — auditoria completa da fonte ADM tensorial](fundamentos/auditoria-fonte-adm-TT-etapa211.md)
- [Etapa 210 — Restrições ADM de segunda ordem e fechamento TT](diario_de_pesquisa/2026-12-15-etapa-210.md)
- [Fundamento — contribuição das restrições de segunda ordem ao setor TT](fundamentos/restricoes-segunda-ordem-setor-TT-etapa210.md)
- [Etapa 209 — Operador linear tensorial na equação ADM](diario_de_pesquisa/2026-12-15-etapa-209.md)
- [Fundamento — derivação e normalização do operador tensorial](fundamentos/operador-linear-tensorial-adm-etapa209.md)
- [Etapa 208 — Síntese provisória da fonte ADM](diario_de_pesquisa/2026-12-15-etapa-208.md)
- [Fundamento — síntese dos blocos TT da fonte ADM](fundamentos/sintese-fonte-adm-etapa208.md)
- [Etapa 207 — Curvatura espacial e projeção TT](diario_de_pesquisa/2026-12-15-etapa-207.md)
- [Fundamento — bloco de Ricci espacial](fundamentos/curvatura-espacial-tensorial-etapa207.md)
- [Etapa 206 — Hessiano covariante do lapse](diario_de_pesquisa/2026-12-15-etapa-206.md)
- [Fundamento — contribuição TT de D_iD_j N](fundamentos/hessiano-covariante-lapse-etapa206.md)
- [Etapa 205 — Produtos quadráticos da curvatura extrínseca](diario_de_pesquisa/2026-12-15-etapa-205.md)
- [Fundamento — bloco TT dos produtos de Eij](fundamentos/produtos-curvatura-extrinseca-etapa205.md)
- [Etapa 204 — Termo de Lie do shift na equação tensorial ADM](diario_de_pesquisa/2026-12-15-etapa-204.md)
- [Fundamento — núcleo de Fourier do termo de Lie do shift](fundamentos/termo-lie-shift-tensorial-etapa204.md)
- [Etapa 203 — Fonte TT da tensão espacial do escalar canônico](diario_de_pesquisa/2026-12-15-etapa-203.md)
- [Fundamento — núcleo de Fourier da fonte tensorial da matéria](fundamentos/fonte-materia-tensorial-etapa203.md)
- [Etapa 202 — Auditoria geométrica independente do setor tensorial](diario_de_pesquisa/2026-12-15-etapa-202.md)
- [Fundamento — equação geométrica ADM e projetor TT](fundamentos/auditoria-geometrica-tensorial-etapa202.md)
- [Etapa 201 — Resposta tensorial da ação ADM completa hQQ](diario_de_pesquisa/2026-12-15-etapa-201.md)
- [Fundamento — resposta tensorial ADM completa](fundamentos/resposta-tensorial-adm-etapa201.md)
- [Etapa 200 — Ação ADM completa tensor–escalar–escalar](diario_de_pesquisa/2026-12-15-etapa-200.md)
- [Fundamento — ação cúbica ADM completa hQQ](fundamentos/vertice-adm-completo-hQQ-etapa200.md)
- [Etapa 199 — Vértice direto tensor–escalar–escalar](diario_de_pesquisa/2026-12-15-etapa-199.md)
- [Fundamento — vértice direto hQQ e projeção TT](fundamentos/vertice-direto-tensor-escalar-etapa199.md)
- [Etapa 198 — Acoplamento ADM em tríades não colineares](diario_de_pesquisa/2026-12-15-etapa-198.md)
- [Fundamento — acoplamento escalar ADM não colinear](fundamentos/acoplamento-adm-nao-colinear-etapa198.md)
- [Etapa 197 — Fonte quadrática e resposta em uma tríade de Fourier](diario_de_pesquisa/2026-12-15-etapa-197.md)
- [Fundamento — resposta de segunda ordem a partir da ação ADM cúbica](fundamentos/resposta-segunda-ordem-triade-etapa197.md)
- [Etapa 196 — Ação cúbica escalar em gauge espacialmente plana (ADM)](diario_de_pesquisa/2026-12-15-etapa-196.md)
- [Fundamento — ação cúbica escalar ADM e restrições lineares](fundamentos/acao-cubica-escalar-adm-etapa196.md)
- [Etapa 195 — Interação cúbica do potencial e diagnóstico perturbativo](diario_de_pesquisa/2026-12-15-etapa-195.md)
- [Fundamento — vértice cúbico e limite da aproximação linear](fundamentos/interacao-cubica-potencial-etapa195.md)
- [Etapa 194 — Robustez bidimensional e sensibilidade a estados iniciais](diario_de_pesquisa/2026-12-15-etapa-194.md)
- [Fundamento — mapa de estabilidade e estados gaussianos iniciais](fundamentos/robustez-estabilidade-etapa194.md)
- [Etapa 193 — Mapa paramétrico de estabilidade assintótica](diario_de_pesquisa/2026-12-15-etapa-193.md)
- [Fundamento — condição analítica e varredura de parâmetros](fundamentos/mapa-estabilidade-parametrica-etapa193.md)
- [Etapa 192 — Evolução numérica dos modos escalares e tensoriais](diario_de_pesquisa/2026-12-15-etapa-192.md)
- [Fundamento — evolução de perturbações cosmológicas](fundamentos/evolucao-modos-perturbacoes-etapa192.md)
- [Etapa 191 — Estabilidade linear da solução FLRW escalar](diario_de_pesquisa/2026-12-15-etapa-191.md)
- [Fundamento — ação quadrática, modos escalares e tensoriais](fundamentos/estabilidade-linear-escalar-etapa191.md)
- [Etapa 190 — Geometria FLRW monotônica e escalar canônico global](diario_de_pesquisa/2026-12-15-etapa-190.md)
- [Fundamento — geometria monotônica e potencial escalar suave](fundamentos/geometria-monotona-escalar-etapa190.md)
- [Etapa 189 — Reconstrução local do potencial escalar](diario_de_pesquisa/2026-12-15-etapa-189.md)
- [Fundamento — potencial local e singularidade na fronteira](fundamentos/reconstrucao-potencial-local-escalar-etapa189.md)
- [Etapa 188 — Incompatibilidade com campo escalar canônico](diario_de_pesquisa/2026-12-15-etapa-188.md)
- [Fundamento — teorema de incompatibilidade do escalar canônico](fundamentos/incompatibilidade-escalar-canonico-pulso-etapa188.md)
- [Etapa 187 — Reconstrução da fonte material do pulso FLRW](diario_de_pesquisa/2026-12-15-etapa-187.md)
- [Fundamento — reconstrução da fonte e condições de energia](fundamentos/reconstrucao-fonte-pulso-flrw-etapa187.md)
- [Etapa 186 — Pulso FLRW assintoticamente estático](diario_de_pesquisa/2026-12-15-etapa-186.md)
- [Fundamento — fator de escala em pulso FLRW](fundamentos/fator-escala-pulso-flrw-etapa186.md)
- [Etapa 185 — Da ação escalar ao potencial dos modos em FLRW](diario_de_pesquisa/2026-12-15-etapa-185.md)
- [Fundamento — ação escalar e potencial dos modos em FLRW](fundamentos/acao-escalar-potencial-modos-flrw-etapa185.md)
- [Etapa 184 — Robustez dos perfis temporais do pulso](diario_de_pesquisa/2026-12-15-etapa-184.md)
- [Fundamento — robustez dos perfis do pulso](fundamentos/robustez-perfis-pulso-etapa184.md)
- [Etapa 183 — Comparação de Born com a solução numérica exata](diario_de_pesquisa/2026-12-15-etapa-183.md)
- [Fundamento — comparação Born e solução exata](fundamentos/comparacao-born-solucao-exata-etapa183.md)
- [Etapa 182 — Origem dinâmica possível do perfil gaussiano](diario_de_pesquisa/2026-12-15-etapa-182.md)
- [Fundamento — origem dinâmica do perfil gaussiano de Bogoliubov](fundamentos/origem-dinamica-perfil-gaussiano-bogoliubov.md)
- [Etapa 181 — Auditoria dimensional do setor Hadamard](diario_de_pesquisa/2026-12-15-etapa-181.md)
- [Auditoria dimensional do setor Hadamard em FLRW](fundamentos/auditoria-dimensional-hadamard-flrw.md)
- [Etapa 180 — Normalização cosmológica e significado físico de $k_c$](diario_de_pesquisa/2026-12-15-etapa-180.md)
- [Fundamento — normalização do fator de escala e conversão de $k_c$ para SI](fundamentos/normalizacao-fator-escala-kc-si.md)
- [Auditoria bibliográfica — normalização FLRW e $k_c$](literatura/auditoria-normalizacao-flrw-kc.md)

## Sequência de trabalho

1. Fixar convenções geométricas e unidades.
2. Definir um ansatz perturbativo covariante e seu regime de validade.
3. Derivar curvatura e equações de Einstein até a ordem pertinente.
4. Investigar média e backreaction sem confundir média da perturbação com média dos termos não lineares.
5. Estabelecer o limite FLRW e confrontar a Lei de Hubble.
6. Fazer auditoria bibliográfica.
7. Só então estudar consequências locais e previsões quantitativas.


## Investigação física transversal — 16/12/2026
- [Padrões, escalas e conjecturas físicas derivadas](fundamentos/padroes-escalas-conjecturas-fisicas-2026-12-16.md)
- [Literatura-escudo: Isaacson, backreaction, gravidade emergente, espuma de Wheeler e Casimir](literatura/literatura-escudo-espaco-nano-oscilante.md)
- [Diário — investigação física derivada dos resultados homologados](diario_de_pesquisa/2026-12-16-investigacao-fisica-derivada.md)

Esta investigação não é uma homologação da Etapa 308 e não altera as pendências das Etapas 178 e 179.


## Benchmark C1 — isotropização estatística
- [Modelo: benchmark estatístico de isotropização C1](modelo/benchmark-estatistico-isotropizacao-C1.md)
- [Verificador: ensemble isotropização C1](verificadores/ensemble_isotropizacao_C1.py)
- [Diário: benchmark estatístico C1 — 16/12/2026](diario_de_pesquisa/2026-12-16-benchmark-estatistico-C1.md)
- [Workflow CI: ensemble-isotropizacao-C1](.github/workflows/ensemble-isotropizacao-C1.yml)


## Generalização C1 — pesos espectrais e correlações (17/12/2026)
- [Modelo analítico: número efetivo de modos e correlações quadrupolares](modelo/generalizacao-C1-pesos-correlacoes.md)
- [Verificador Python: ensemble ponderado e correlacionado](verificadores/C1_pesos_correlacoes.py)
- [Diário: generalização C1 com pesos e correlações](diario_de_pesquisa/2026-12-17-generalizacao-C1-pesos-correlacoes.md)
- [Workflow CI](.github/workflows/C1-pesos-correlacoes.yml)


## C1 — derivação pelo tensor de tensão escalar (17/12/2026)
- [Derivação do tensor de tensão e média de fase](modelo/C1-tensor-tensao-campo-escalar.md)
- [Verificador numérico](verificadores/C1_tensao_campo_escalar.py)
- [Diário de pesquisa](diario_de_pesquisa/2026-12-17-C1-tensor-tensao-campo-escalar.md)
- [Workflow CI](.github/workflows/C1-tensao-campo-escalar.yml)


## C1 — coerência e correlação de fases (17/12/2026)
- [Tensor de tensão com fases correlacionadas](modelo/C1-fases-correlacionadas-tensor-escalar.md)
- [Verificador Monte Carlo](verificadores/C1_fases_correlacionadas.py)
- [Diário de pesquisa](diario_de_pesquisa/2026-12-17-C1-fases-correlacionadas.md)
- [Workflow CI](.github/workflows/C1-fases-correlacionadas.yml)


## C1 — média temporal e degenerescência espectral (17/12/2026)
- [Derivação da covariância temporal](modelo/C1-media-temporal-frequencias.md)
- [Verificador de média temporal](verificadores/C1_media_temporal_frequencias.py)
- [Diário da investigação](diario_de_pesquisa/2026-12-17-C1-media-temporal-frequencias.md)
- [Workflow CI](.github/workflows/C1-media-temporal-frequencias.yml)


## C1 — primeiro teste de Floquet (17/12/2026)
- [Modelo de ressonância paramétrica](modelo/C1-floquet-ressonancia-parametrica.md)
- [Verificador de Floquet](verificadores/C1_floquet_ressonancia.py)
- [Diário e protocolo](diario_de_pesquisa/2026-12-17-C1-floquet-ressonancia.md)
- [Workflow CI](.github/workflows/C1-floquet-ressonancia.yml)


## C1 — amplitude da banda de Floquet (17/12/2026)
- [Dependência da banda com a amplitude](modelo/C1-floquet-amplitude.md)
- [Verificador Python](verificadores/C1_floquet_amplitude.py)
- [Diário de pesquisa](diario_de_pesquisa/2026-12-17-C1-floquet-amplitude.md)
- [Workflow CI](.github/workflows/C1-floquet-amplitude.yml)


## C1 — Floquet com amortecimento (17/12/2026)
- [Limiar de instabilidade com amortecimento](modelo/C1-floquet-amortecimento.md)
- [Verificador Python](verificadores/C1_floquet_amortecimento.py)
- [Diário de pesquisa](diario_de_pesquisa/2026-12-17-C1-floquet-amortecimento.md)
- [Workflow CI](.github/workflows/C1-floquet-amortecimento.yml)


## C1 — convergência do limiar amortecido (17/12/2026)
- [Modelo e protocolo](modelo/C1-floquet-limiar-convergencia.md)
- [Verificador Python](verificadores/C1_floquet_limiar_convergencia.py)
- [Diário](diario_de_pesquisa/2026-12-17-C1-floquet-limiar-convergencia.md)
- [Workflow CI](.github/workflows/C1-floquet-limiar-convergencia.yml)


## C1 — mapa de estabilidade de Floquet (17/12/2026)
- [Modelo e classificação](modelo/C1-mapa-estabilidade-floquet.md)
- [Verificador Python](verificadores/C1_mapa_estabilidade_floquet.py)
- [Diário](diario_de_pesquisa/2026-12-17-C1-mapa-estabilidade-floquet.md)
- [Workflow CI](.github/workflows/C1-mapa-estabilidade-floquet.yml)


## C1 — bandas secundárias de Floquet (17/12/2026)
- [Modelo e protocolo](modelo/C1-bandas-secundarias-floquet.md)
- [Verificador Python](verificadores/C1_bandas_secundarias_floquet.py)
- [Diário](diario_de_pesquisa/2026-12-17-C1-bandas-secundarias-floquet.md)
- [Workflow CI](.github/workflows/C1-bandas-secundarias-floquet.yml)


## C1 — convergência das bandas secundárias (17/12/2026)
- [Protocolo e critérios](modelo/C1-convergencia-bandas-secundarias.md)
- [Verificador](verificadores/C1_convergencia_bandas_secundarias.py)
- [Diário](diario_de_pesquisa/2026-12-17-C1-convergencia-bandas-secundarias.md)
- [Workflow CI](.github/workflows/C1-convergencia-bandas-secundarias.yml)


## C1 — bandas secundárias amortecidas (17/12/2026)
- [Formulação e protocolo](modelo/C1-bandas-secundarias-amortecidas.md)
- [Verificador](verificadores/C1_bandas_secundarias_amortecidas.py)
- [Diário](diario_de_pesquisa/2026-12-17-C1-bandas-secundarias-amortecidas.md)
- [Workflow CI](.github/workflows/C1-bandas-secundarias-amortecidas.yml)


## C1 — mapa discreto dos limiares amortecidos (17/12/2026)
- [Modelo e protocolo](modelo/C1-mapa-limiares-bandas-amortecidas.md)
- [Verificador](verificadores/C1_mapa_limiares_bandas_amortecidas.py)
- [Diário](diario_de_pesquisa/2026-12-17-C1-mapa-limiares-bandas-amortecidas.md)
- [Workflow CI](.github/workflows/C1-mapa-limiares-bandas-amortecidas.yml)



## C1 — varredura adaptativa das bandas secundárias amortecidas (17/12/2026)
- [Modelo e protocolo](modelo/C1-varredura-adaptativa-bandas-secundarias.md)
- [Verificador](verificadores/C1_varredura_adaptativa_bandas_secundarias.py)
- [Diário](diario_de_pesquisa/2026-12-17-C1-varredura-adaptativa-bandas-secundarias.md)
- [Workflow CI](.github/workflows/C1-varredura-adaptativa-bandas-secundarias.yml)


## C1 — refinamento de bandas secundárias em janelas ampliadas (17/12/2026)
- [Modelo e protocolo](modelo/C1-refinamento-janelas-ampliadas-bandas.md)
- [Verificador](verificadores/C1_refinamento_janelas_ampliadas_bandas.py)
- [Diário](diario_de_pesquisa/2026-12-17-C1-refinamento-janelas-ampliadas-bandas.md)
- [Workflow CI](.github/workflows/C1-refinamento-janelas-ampliadas-bandas.yml)


## C1 — interpolação subgrade do máximo espectral (17/12/2026)
- [Modelo e protocolo](modelo/C1-pico-interpolacao-subgrade-gamma003.md)
- [Verificador](verificadores/C1_pico_interpolacao_subgrade_gamma003.py)
- [Diário](diario_de_pesquisa/2026-12-17-C1-pico-interpolacao-subgrade-gamma003.md)
- [Workflow CI](.github/workflows/C1-pico-interpolacao-subgrade-gamma003.yml)


## C1 — janela espectral e máximos concorrentes (γ = 0,03)
- [Modelo e protocolo](modelo/C1-janela-espectral-maximos-concorrentes-gamma003.md)
- [Verificador](verificadores/C1_janela_espectral_maximos_concorrentes_gamma003.py)
- [Diário](diario_de_pesquisa/2026-12-17-C1-janela-espectral-maximos-concorrentes-gamma003.md)
- [Workflow CI](.github/workflows/C1-janela-espectral-maximos-concorrentes-gamma003.yml)


## C1 — domínio espectral ampliado (γ = 0,03)
- [Modelo e protocolo](modelo/C1-dominio-espectral-ampliado-gamma003.md)
- [Verificador](verificadores/C1_dominio_espectral_ampliado_gamma003.py)
- [Diário](diario_de_pesquisa/2026-12-17-C1-dominio-espectral-ampliado-gamma003.md)
- [Workflow CI](.github/workflows/C1-dominio-espectral-ampliado-gamma003.yml)


## C1 — domínio espectral ampliado (γ = 0,03)
- [Modelo e resultados](modelo/C1-dominio-espectral-ampliado-gamma003.md)
- [Verificador](verificadores/C1_dominio_espectral_ampliado_gamma003.py)
- [Diário](diario_de_pesquisa/2026-12-17-C1-dominio-espectral-ampliado-gamma003.md)
- [Workflow CI](.github/workflows/C1-dominio-espectral-ampliado-gamma003.yml)


## C1 — convergência dos picos concorrentes (γ = 0,03)
- [Modelo](modelo/C1-picos-concorrentes-convergencia-gamma003.md)
- [Verificador](verificadores/C1_picos_concorrentes_convergencia_gamma003.py)
- [Diário](diario_de_pesquisa/2026-12-17-C1-picos-concorrentes-convergencia-gamma003.md)
- [Workflow CI](.github/workflows/C1-picos-concorrentes-convergencia-gamma003.yml)

## C1 — diagnóstico ponto a ponto do discriminante e da neutralidade (γ = 0,03) — verificador/workflow adicionados; CI pendente
- [Diário](diario_de_pesquisa/2026-12-16-C1-diagnostico-discriminante-neutralidade-gamma003.md)
- [Verificador](verificadores/C1_diagnostico_discriminante_neutralidade_gamma003.py)
- [Workflow](.github/workflows/C1-diagnostico-discriminante-neutralidade-gamma003.yml)


## Normalização dimensional — Etapa 182
- [Calibração condicional de (k_c) para uma escala nominal de 1 nm](fundamentos/calibracao-condicional-kc-escala-nanometrica.md)
- [Diário de pesquisa](diario_de_pesquisa/2026-12-17-calibracao-condicional-kc-nanometro.md)
- Distingue (1/k_c) de (2\pi/k_c); para ̄k_c=1, as massas de referência condicionais são 197,327 eV e 1,23984 keV, respectivamente. Não escolhe massa física nem identifica (k_c) com uma escala métrica real.


- [Etapa 183 — filtro gaussiano como fluxo de calor espacial](fundamentos/filtro-gaussiano-fluxo-calor-espacial.md) — identidade exata com o semigrupo de calor; raio e-fold e RMS do núcleo; auditoria confirmou que o filtro multiplica a amplitude Bogoliubov e que observáveis quadráticos usam seu quadrado. Não deriva a origem dinâmica de k_c.

- **Auditoria de quarta ordem (k=3,4):** os coeficientes racionais propostos na seção 14 foram reclassificados como provisórios/não verificados, pois falta script reprodutível de recorrência racional e certificados dos truncamentos. Os ajustes numéricos são apenas consistência, não prova.

- **Recorrência racional de Fourier (k=3,4):** coeficientes de quarta ordem reproduzidos exatamente com `Fraction`; script `simulacoes/recorrencia_fourier_racional_ordem4.py`, 6 testes aprovados na CI `50167513598`, incluindo cortes J=4,5,6. Resultados: k=3 `67711/4000`; k=4 `35651/4320`. O algoritmo não cobre k=1,2 (degenerescência).


## Caderno narrativo e memória da investigação
- [Caderno narrativo da investigação — Espaço Nano-Oscilante (17/12/2026)](diario_de_pesquisa/caderno-narrativo-da-investigacao-espaco-nano-oscilante-2026-12-17.md) — percurso conceitual, perturbação espectral, recorrência racional, resultados computacionais, limites físicos e perguntas abertas; base editorial para futuro livro, sem substituir as derivações técnicas.
