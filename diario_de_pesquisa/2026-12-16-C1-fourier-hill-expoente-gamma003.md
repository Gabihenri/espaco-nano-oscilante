# Diário — expoente Fourier–Hill independente para C1

**Data:** 16/12/2026

Foi preparado um método espectral independente para calcular o expoente característico da equação de Mathieu na banda estreita. A expansão de Floquet usa o setor antiperiódico (\nu=1-i\sigma), identificado pelo multiplicador dominante negativo da monodromia. A matriz de Hill tridiagonal é truncada em seis tamanhos, de (N=6) a (N=20).

O expoente espectral será comparado com (\sigma=2(\mu_q+\gamma)/\Omega), obtido pela integração direta do oscilador amortecido. A parte imaginária residual do autovalor e a variação entre truncagens serão reportadas, evitando tratar a aproximação finita como solução exata.

**Estado:** verificador e workflow adicionados; CI pendente.

- [Formulação e protocolo](../modelo/C1-fourier-hill-expoente-gamma003.md)
- [Mapeamento Mathieu](../modelo/C1-mapeamento-mathieu.md)
- [Verificador](../verificadores/C1_fourier_hill_expoente_gamma003.py)
- [Workflow](../.github/workflows/C1-fourier-hill-expoente-gamma003.yml)
