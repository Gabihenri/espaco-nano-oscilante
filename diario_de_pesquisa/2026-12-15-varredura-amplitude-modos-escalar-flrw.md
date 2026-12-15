# Varredura de amplitude inicial e modos escalares

**Data:** 15/12/2026  
**Pergunta:** a massa efetiva negativa e a amplificação transitória observadas na integração de referência persistem para outras amplitudes iniciais?

## Configuração

Campo canônico com \(V(\chi)=m^2\chi^2/2\), FLRW plano, \(M_{\rm Pl}=m=1\), ramo expansivo. Foram testados \(\chi_0=0.5,1,2,3\), \(a_0=1\), \(\dot\chi_0=0\), modos \(k=0,1,3,10\), \(Q_k(0)=1\), \(\dot Q_k(0)=0\), no intervalo \(t\in[0,30]\).

## Resultado

O mínimo de \(M_Q^2\) foi positivo para \(\chi_0=0.5\) (0.041660) e negativo para \(\chi_0=1,2,3\) (−0.496146, −0.895539, −0.976607). A massa efetiva negativa, portanto, não é universal.

O máximo amostrado de \(|Q_0|\) foi 1.0000, 1.2305, 2.4495 e 3.6742 para as quatro amplitudes. Para \(k=1\), foi 1.0000, 1.0000, 1.8249 e 3.2408. Os modos \(k=3,10\) não excederam a amplitude inicial na malha amostrada. São resultados clássicos dependentes das condições iniciais.

## Testes e limites

- Integrações de fundo e modos concluídas localmente com SciPy.
- Restrição de Friedmann reconstruída com resíduo em precisão de máquina; por usar a mesma expressão na definição de \(H\), não valida independentemente a dinâmica.
- Não executado no GitHub Actions nesta publicação.
- Não calculados espectro quântico, backreaction, estabilidade não linear ou compatibilidade observacional.
- Nenhuma escala física nanométrica foi atribuída.

## Próximo passo

Estudar convergência numérica e sensibilidade a tolerâncias e passo máximo antes de ampliar a varredura ou interpretar os crescimentos como características físicas robustas.
