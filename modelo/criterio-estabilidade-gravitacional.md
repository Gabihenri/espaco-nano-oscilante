# Critério para estabilidade gravitacional do padrão oscilatório

## 1. Três níveis que não devem ser confundidos

1. **Campo de teste:** resolver Klein-Gordon em uma métrica fixada.
2. **Perturbações lineares acopladas:** resolver simultaneamente as perturbações do campo e da métrica, incluindo vínculos de Einstein.
3. **Estabilidade não linear:** controlar a evolução completa para dados iniciais próximos, incluindo transferência de energia entre modos.

A estabilidade no primeiro nível não implica estabilidade nos níveis seguintes.

## 2. Sistema linearizado necessário

Escrever
\[
g_{\mu\nu}=\bar g_{\mu\nu}+h_{\mu\nu},
\qquad
\chi^a=\bar\chi^a+\delta\chi^a.
\]
A ordem linear exige resolver
\[
\delta G_{\mu\nu}[h]
=8\pi G\,\delta T_{\mu\nu}[h,\delta\chi],
\]
junto com
\[
\delta(\Box\chi^a-V_{,a})=0.
\]
Os vínculos de Hamilton e momento devem ser satisfeitos nos dados iniciais. Para o ansatz inhomogêneo, a decomposição de perturbações em modos de Fourier pode acoplar diferentes números de onda por causa da periodicidade espacial do fundo.

## 3. Diagnósticos

Para uma integração numérica, monitorar:
- resíduos dos vínculos de Einstein;
- energia total e conservação covariante;
- espectro de Fourier das perturbações;
- norma da tensão anisotrópica;
- crescimento de perturbações gauge-invariantes;
- convergência com resolução espacial e passo temporal.

Uma taxa positiva de crescimento só pode ser interpretada como instabilidade física após excluir modos de gauge, erros numéricos e violações dos vínculos.

## 4. Critério operacional

O padrão será considerado linearmente estável apenas se, para uma classe explicitada de perturbações iniciais:
- não houver modo físico com crescimento exponencial não controlado no intervalo estudado;
- os vínculos permanecerem satisfeitos dentro da convergência numérica;
- as amplitudes e tensões residuais permanecerem dentro de limites previamente definidos;
- o resultado persistir sob refinamento da malha e variação das condições iniciais.

Uma simulação finita não prova estabilidade não linear global. Ela pode apenas fornecer evidência numérica em um domínio e intervalo determinados.
