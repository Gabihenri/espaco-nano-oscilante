# Diário — primeiro teste de Floquet para ressonância paramétrica

**Data:** 17/12/2026  
**Trilha:** C1, teste dinâmico exploratório.

## Pergunta

Uma modulação periódica da frequência efetiva pode amplificar um modo mesmo quando o oscilador não é instável no caso não modulado?

## Modelo de teste

\[
\ddot q+[\omega_0^2+\epsilon\cos(\Omega t)]q=0.
\]
A estabilidade é determinada pelos multiplicadores da matriz de monodromia em um período. O expoente de Floquet positivo sinaliza crescimento exponencial.

## Protocolo

- \(\omega_0=1\), \(\epsilon=0.2\);
- varredura de 41 valores de \(\Omega\) no intervalo [1.6, 2.4];
- 4096 subpassos por período;
- propagadores de oscilador congelado no ponto médio;
- controles com \(\epsilon=0\).

## Critérios de auditoria

1. Determinante da monodromia próximo de um.
2. Banda de crescimento detectada e envolvendo a vizinhança de \(2\omega_0\).
3. Pico de crescimento próximo da ressonância paramétrica primária.
4. Controles não modulados sem crescimento exponencial.

## Limite

Este é um oscilador de Mathieu/Hill usado como laboratório matemático. A equação não foi derivada do Espaço Nano-Oscilante. Resultado positivo valida o código e o mecanismo no modelo-teste, não a ocorrência cosmológica da ressonância.

## Estado

**EM TESTE:** banda de Floquet no modelo linear periódico.  
**EM ABERTO:** origem física da modulação e extensão para FLRW/autogravitação.
