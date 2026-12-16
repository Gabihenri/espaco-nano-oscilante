# Extensão do alcance numérico da expansão local da dobra C1 (γ = 0,03)

**Data:** 16/12/2026  
**Estado:** protocolo registrado; CI pendente.

## Motivação

A etapa anterior (CI 49831508957) validou 48 raízes em oito amplitudes até \(\delta=10^{-5}\), com erro relativo corrigido máximo \(1,66834\times10^{-5}\) e ganho de até 298,8 vezes sobre a expansão de um termo. A extensão investiga quatro amplitudes adicionais, até \(\delta=10^{-4}\), para identificar a degradação da aproximação.

## Protocolo

- \(\delta=10^{-5},2\times10^{-5},5\times10^{-5},10^{-4}\).
- Dois ramos da condição direta \(F(\varepsilon,\Omega)=0\).
- Três configurações DOP853.
- Comparação da expansão de um termo e da expansão corrigida.
- Controles de Liouville, resíduo de \(F\), dispersão entre raízes e ganho da correção.

O teste é diagnóstico de extensão, não pressupõe que a precisão anterior se mantenha. O limite de aceitação foi relaxado para \(E_2\leq10^{-2}\), com ganho mínimo de dez vezes, para permitir observar degradação gradual sem declarar falha prematura.

## Limites

A localização por mudança de sinal e as quatro amplitudes não excluem outras raízes, tangências ou componentes intermediárias. Mesmo que o teste passe, não será certificado um raio de convergência nem validade global.
