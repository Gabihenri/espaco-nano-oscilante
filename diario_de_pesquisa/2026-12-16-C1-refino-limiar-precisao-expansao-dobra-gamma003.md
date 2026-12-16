# Refinamento do limiar de precisão da expansão local da dobra C1 (γ = 0,03)

**Data:** 16/12/2026  
**Estado:** protocolo registrado; CI pendente.

## Motivação

A extensão homologada até \(\delta=10^{-4}\) mostrou erro relativo corrigido máximo de \(8,37\times10^{-5}\) em \(5\times10^{-5}\) e \(1,68\times10^{-4}\) em \(10^{-4}\). Portanto, a faixa de cruzamento do critério operacional \(E_2=10^{-4}\) está entre esses valores.

## Protocolo

- Cinco amplitudes: \(\delta=5,5;5,75;6,0;6,25;6,5\times10^{-5}\).
- Dois ramos, três configurações DOP853 e raízes diretas de \(F=0\).
- Cálculo do erro relativo \(E_2=|\Omega_{\rm raiz}-\Omega_{\rm dois\ termos}|/(C\sqrt\delta)\).
- Comparação com a aproximação de um termo, dispersão entre configurações e identidade de Liouville.

O verificador é diagnóstico: não força aprovação do limite \(10^{-4}\), mas registra a tendência para localizar o cruzamento operacional.

## Limites

O cruzamento do erro em uma malha discreta é dependente da métrica adotada, do intervalo de amplitudes e do modelo C1. Não define um raio de convergência matemático nem uma validade global.
