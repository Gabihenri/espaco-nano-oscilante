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


## Auditoria da CI — execução 49773398325

Job `153337638315`: **completed / success**. Os 41 pontos da varredura passaram pelo critério de determinante \(|\det M-1|\le10^{-10}\). A banda primária detectada na malha foi:
\[
1.900\le\Omega\le2.080,
\]
com 10 pontos instáveis segundo o limiar \(\mu>10^{-4}\). O máximo ocorreu em \(\Omega=2.000=2\omega_0\), com
\[
\mu_{\max}=0.049941565.
\]
O controle não modulado \(\epsilon=0\) permaneceu estável nos três valores testados.

**Conclusão:** a CI reproduziu a primeira banda paramétrica do oscilador periódico escolhido. O resultado é matemático/computacional para este toy model. Não demonstra que a modulação exista no campo cosmológico, nem determina uma taxa de crescimento física do Espaço Nano-Oscilante.
