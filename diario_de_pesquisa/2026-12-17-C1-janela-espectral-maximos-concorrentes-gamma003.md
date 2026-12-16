# Diário — janela espectral e máximos concorrentes (γ = 0,03)

**Data:** 17/12/2026  
**Trilha:** C1 — Floquet amortecido.

## Experimento e CI

A auditoria de cinco meias-larguras (0,06; 0,08; 0,12; 0,16; 0,24), com 13 amplitudes, espaçamento-alvo 2,5×10⁻⁵ e 2048 subpassos, foi concluída na [CI 49782676168](https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49782676168), job `window-audit` — sucesso.

## Resultados

- Para 0,06–0,16: 13/13 interpolações aceitas em cada janela; inclinação ≈0,128666849951 e curvatura ≈0,36348819.
- Diferença máxima da curvatura em relação à janela 0,16: ≈2,51×10⁻⁹.
- O pico interpolado ficou entre 0,638111125830 e 0,638138072251; não encostou nas bordas.
- Para meia-largura 0,24: 0/13 interpolações aceitas; o máximo amostrado ficou na borda superior, em frequência ≈0,906366599136. O ajuste global nessa janela deu curvatura -5,65611144, que não deve ser interpretada como curvatura local do mesmo pico.
- O determinante da monodromia permaneceu com erro máximo ≈2,542×10⁻¹⁴.

## Decisão

A curvatura positiva local ≈0,36348819 está homologada somente para as quatro janelas menores e para a grade/protocolo usados. A janela 0,24 evidencia efeito de borda ou mudança de região espectral e impede a extrapolação. A contagem discreta encontrou no máximo um pico positivo interior por amostra, mas não certifica unicidade contínua nem ausência de outros extremos.

## Próximo passo

Executar varredura espectral ampliada com resolução declarada, para descobrir onde o ramo crescente que alcançou a borda em meia-largura 0,24 encontra um máximo interior (se encontrar) e comparar esse máximo com a banda local previamente estudada.

- [Modelo e critérios](../modelo/C1-janela-espectral-maximos-concorrentes-gamma003.md)
- [Verificador](../verificadores/C1_janela_espectral_maximos_concorrentes_gamma003.py)
- [Workflow](../.github/workflows/C1-janela-espectral-maximos-concorrentes-gamma003.yml)

Nenhuma conclusão de ressonância física do Espaço Nano-Oscilante é autorizada por este oscilador de Mathieu com coeficientes prescritos.
