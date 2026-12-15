# Assíntota ultravioleta da média de fase dos estados Hadamard

## Questão

A resposta média dos estados excitados aproxima-se de uma contribuição radiativa quando a escala espectral \(k_c\) cresce? Este teste investiga o limite ultravioleta do campo escalar livre massivo e minimamente acoplado, em um fundo FLRW prescrito.

## Derivação assintótica

A média uniforme sobre a fase de Bogoliubov elimina o termo de interferência e deixa
\[
\langle\Delta |X_k|^2\rangle_\theta
=2b^2e^{-2(k/k_c)^2}|X_k|^2.
\]
Para \(k\gg ma,\mathcal H\), os modos de alta frequência têm
\[
|v_k|^2\simeq\frac1{2k},\qquad
|q_k|^2\simeq\frac{k}{2},\qquad q_k=v_k'-\mathcal H v_k.
\]
Assim, o núcleo da densidade é \(|q_k|^2+k^2|v_k|^2\simeq k\), enquanto o núcleo da pressão é
\[
|q_k|^2-\frac{k^2}{3}|v_k|^2\simeq\frac{k}{3}.
\]
Com a medida espectral \(k^2/(4\pi^2a^4)\), resulta
\[
\Delta\rho_{\rm UV}\simeq
\frac{b^2}{2\pi^2a^4}
\int_0^\infty k^3e^{-2(k/k_c)^2}\,dk
=\boxed{\frac{b^2k_c^4}{16\pi^2a^4}},
\]
e
\[
\boxed{\Delta p_{\rm UV}/\Delta\rho_{\rm UV}\simeq1/3}.
\]
São previsões assintóticas para \(k_c\) suficientemente grande, não identidades exatas para toda escala.

## Protocolo

- Campo escalar livre, massivo, minimamente acoplado, \(m=1\).
- Fundo FLRW suave, estático no passado e \(a(\eta)=\eta^2\) para \(\eta\ge1\).
- Estado de referência Hadamard obtido por evolução do vácuo de Minkowski passado.
- Média uniforme sobre a fase, amplitude \(b=0.1\).
- \(k_c\in\{4,8,12\}\), em \(\eta=1.2\) e \(2.0\).
- Integração principal \(K=72,\Delta k=0.05\).
- Controles independentes: \(K=60\) contra \(72\), e \(\Delta k=0.1\) contra \(0.05\).
- Verificação do Wronskiano dos modos de referência.

## Resultados

Unidades naturais \(m^4\). A coluna \(\Delta\rho/\Delta\rho_{\rm UV}\) compara a integral numérica com a expressão líder assintótica.

### Em \(\eta=1.2\)

| \(k_c\) | \(\Delta\rho\) | \(\Delta p\) | \(w_\Delta\) | \(\Delta\rho/\Delta\rho_{\rm UV}\) |
|---:|---:|---:|---:|---:|
| 4 | \(5.2324040\times10^{-3}\) | \(4.7339847\times10^{-4}\) | 0.09047 | 1.38781 |
| 8 | \(6.8062587\times10^{-2}\) | \(2.1378263\times10^{-2}\) | 0.31410 | 1.12828 |
| 12 | \(3.2056942\times10^{-1}\) | \(1.0727562\times10^{-1}\) | 0.33464 | 1.04970 |

### Em \(\eta=2.0\)

| \(k_c\) | \(\Delta\rho\) | \(\Delta p\) | \(w_\Delta\) | \(\Delta\rho/\Delta\rho_{\rm UV}\) |
|---:|---:|---:|---:|---:|
| 4 | \(1.2696097\times10^{-4}\) | \(3.1495125\times10^{-5}\) | 0.24807 | 2.00489 |
| 8 | \(1.2853587\times10^{-3}\) | \(3.1740611\times10^{-4}\) | 0.24694 | 1.26860 |
| 12 | \(5.7430481\times10^{-3}\) | \(1.6193623\times10^{-3}\) | 0.28197 | 1.11964 |

A razão \(w_\Delta\) aproxima-se de \(1/3\) conforme \(k_c\) cresce, embora a aproximação seja mais lenta em \(\eta=2\). A densidade também se aproxima da expressão ultravioleta líder. Isso é coerente com o domínio progressivo dos modos de alta frequência.

## Validação numérica

CI aprovada: [run 49646068046](https://github.com/Gabihenri/espaco-nano-oscilante/actions/runs/49646068046).

- Erro máximo do Wronskiano: \(1.037\times10^{-11}\).
- Diferença relativa máxima ao refinar \(\Delta k=0.1\to0.05\): \(1.551\times10^{-10}\).
- Diferença relativa máxima ao variar \(K=60\to72\): \(3.447\times10^{-10}\).

## Interpretação e limites

1. O comportamento radiativo \(w_\Delta\to1/3\) é o resultado esperado para uma contribuição dominada por modos relativísticos de alta frequência.
2. O crescimento líder \(k_c^4/a^4\) não é uma constante cosmológica; a dependência \(a^{-4}\) é característica de radiação.
3. O resultado não indica que a contribuição seja matéria física observada: \(b\) e \(k_c\) foram prescritos, não derivados de uma dinâmica.
4. A geometria FLRW é externa ao cálculo; não foi resolvida a equação semiclassica com retroação.
5. \(k_c\) é uma escala espectral conforme do modelo. Não há identificação demonstrada com comprimento nanométrico em unidades SI.
6. O campo escalar livre usado como laboratório matemático ainda não foi identificado com o setor nano-oscilante hipotético.

## Reprodutibilidade

- Verificador: verificadores/assintotica_uv_media_fase_hadamard.py.
- Dependência: verificadores/estados_hadamard_excitados_flrw.py.
- Workflow: .github/workflows/assintotica-uv-media-fase-hadamard.yml.
