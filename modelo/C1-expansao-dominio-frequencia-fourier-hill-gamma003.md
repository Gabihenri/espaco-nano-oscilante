# C1 — expansão do domínio de frequência por Fourier–Hill (γ = 0,03)

## Objetivo

Testar se a janela positiva local observada anteriormente permanece única quando o intervalo de frequência é ampliado substancialmente, mantendo a faixa estreita de amplitudes já auditada.

## Protocolo

- amplitudes: cinco valores uniformes entre 0,7120757568125 e 0,7120758544625;
- frequências: 101 pontos uniformes em [0,6375; 0,6395], intervalo 22,2 vezes maior que o domínio anterior [0,63808; 0,63817];
- Fourier–Hill no ramo antiperiódico, truncagens N=8,12,16;
- refinamento das duas raízes neutras por Brent;
- checagem DOP853 nas fronteiras;
- controle do determinante de Liouville.

A unicidade é testada apenas na grade e no ramo especificados. A busca de raízes exige que a janela positiva permaneça interior ao intervalo ampliado.

## Estado

Verificador e workflow adicionados; CI pendente.

## Limites

O protocolo amplia apenas a frequência, não a amplitude. Não exclui outros ramos de Floquet nem bandas fora do intervalo [0,6375; 0,6395]. O modelo continua sendo um oscilador com modulação prescrita, não uma derivação física do Espaço Nano-Oscilante.
