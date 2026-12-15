# Registro: perturbações lineares do campo escalar em FLRW

**Data:** 15/12/2026  
**Pergunta:** o modelo escalar canônico com potencial quadrático apresenta instabilidade cinética ou de gradiente no regime linear?

## Hipóteses e formulação

Mantivemos um único campo escalar canônico, minimamente acoplado, em fundo FLRW plano. Usamos a variável de Mukhanov–Sasaki \(v=z\mathcal R\), com \(z=a\dot\chi/H\), e a ação quadrática
\[
S^{(2)}=\frac12\int d\tau d^3x
\left[(v')^2-(\nabla v)^2+\frac{z''}{z}v^2\right].
\]
A equação de modos é
\[
v_k''+\left(k^2-\frac{z''}{z}\right)v_k=0.
\]

## Resultado

- O termo cinético tem sinal positivo no modelo canônico.
- O termo de gradiente tem sinal padrão, com velocidade de som \(c_s^2=1\); não há instabilidade de gradiente de alta frequência.
- O termo efetivo \(z''/z\) pode afetar modos de grande escala e depende da solução de fundo. A estabilidade global não foi demonstrada.
- Em pontos de retorno \(\dot\chi=0\), a variável comóvel \(\mathcal R\) e a expressão baseada em \(z\) exigem tratamento especial. A variável de campo em gauge espacialmente plano \(Q\) é uma alternativa regular.
- Os modos tensoriais obedecem \(u_k''+(k^2-a''/a)u_k=0\) na relatividade geral.

## Verificação

O verificador simbólico confirmou a equação de Euler–Lagrange da ação quadrática e a transformação algébrica entre \(Q\) e \(v=aQ\). O mesmo teste foi reproduzido localmente com SymPy e ambas as identidades resultaram em zero.

## Limitações

Não foi integrado um fundo cosmológico com condições iniciais numéricas. Não foram calculados espectros, crescimento de modos ou limites observacionais. Nenhum mecanismo de geração de oscilações espaciais nanométricas foi obtido. O resultado não demonstra a hipótese central do projeto.

## Artefatos

- [Estudo teórico](../fundamentos/perturbacoes-lineares-estabilidade-escalar-flrw.md)
- [Verificador simbólico](../verificadores/perturbacoes_lineares_escalar_flrw.py)

## Próximo passo

Escolher condições iniciais explícitas para \((a,\chi,\dot\chi)\), integrar o sistema de fundo com \(V=\tfrac12m^2\chi^2\) e avaliar numericamente os coeficientes efetivos dos modos, incluindo a passagem por pontos de retorno do campo.
