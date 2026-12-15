# Etapa 116 — completude cinemática no centro de momento

## 1. Estado inicial
Branch `main`; HEAD verificado: `6c452c7e0d8e6e2aecfec9ab5bcf3113c1f8e5f0`.

## 2. Questão
A Etapa 115 encontrou uma família on-shell de duas variáveis, radial e angular, mas deixou em aberto se existia outra deformação independente que alterasse a transferência. Antes de inventar uma nova coordenada, é necessário contar e resolver os graus de liberdade cinemáticos no setor de espalhamento considerado.

## 3. Cinemática geral no centro de momento
Consideramos o processo físico (L+L\to T+L), com os dois modos incidentes longitudinais tendo a mesma velocidade (a), e velocidades (a) e (b) para os modos longitudinais e transversal finais. No referencial de centro de momento, os momentos incidentes são necessariamente opostos e têm o mesmo módulo (P>0):
[
\mathbf p_0=P\hat x,\qquad \mathbf p_1=-P\hat x.
]
A conservação de momento impõe que os dois momentos finais também sejam opostos, com módulo comum (R). A conservação de energia fornece
[
2aP=(a+b)R
\quad\Longrightarrow\quad
R=rP,\qquad r=\frac{2a}{a+b}.
]
O único grau de liberdade angular relativo, após remover a rotação global, é o ângulo (\theta) entre o momento incidente e o momento final. Logo, a família é
[
\mathbf p_2=-rP(\cos\theta,\sin\theta),\qquad
\mathbf p_3=rP(\cos\theta,\sin\theta).
]
Incluindo a escala (P=\rho), as variáveis ((\rho,\theta)) parametrizam todo esse setor COM, não apenas uma subfamília escolhida arbitrariamente.

Na convenção de todas as pernas entrando, os quatro momentos e frequências são
[
(k_0,\omega_0)=(\rho\hat x,a\rho),\quad
(k_1,\omega_1)=(-\rho\hat x,a\rho),
]
[
(k_2,\omega_2)=(-r\rho n,-br\rho),\quad
(k_3,\omega_3)=(r\rho n,-ar\rho),
\quad n=(\cos\theta,\sin\theta).
]
A conservação de energia e momento e as quatro relações de dispersão são satisfeitas identicamente.

## 4. Transferência e denominador
Para o canal longitudinal ((0,2)|(1,3)),
[
Q=-(k_0+k_2),\qquad \Omega=-(\omega_0+\omega_2).
]
A substituição dá exatamente
[
D_L=\Omega^2-a^2Q^2
=2a^2r\rho^2(\cos\theta-1).
]
Introduzindo o déficit de transferência
[
u=1-\cos\theta\geq0,
]
obtemos
[
\boxed{D_L=-2a^2r\rho^2u.}
]
Portanto, dentro do setor COM, a transferência longitudinal não pode variar independentemente de (\rho) e (\theta): sua variação é determinada pelo único ângulo relativo e pela escala. Não há uma terceira coordenada cinemática independente nesse processo COM.

A derivada angular (\partial_\theta D_L) se anula em (\theta=0), mas em (u) o denominador é linear. A mudança (u\sim\theta^2/2) não é uma mudança analítica local invertível em torno de (\theta=0): (du/d\theta=0). Assim, a ordem quadrática em (\theta) é compatível com um zero linear no déficit de transferência (u), que é uma coordenada de fronteira não negativa. Isso esclarece a geometria sem apagar o comportamento angular da amplitude.

Usando o numerador da Etapa 113, (N_L\sim n_1\theta), segue
[
\mathcal M_L\sim \frac{\text{constante}}{\theta}
\sim \frac{\text{constante}}{\sqrt{u}}.
]
Esse comportamento é singular também em (u\to0^+) nessa contribuição longitudinal. A análise, contudo, ainda não decide se a soma completa de canais e polarizações cancela essa singularidade.

## 5. Alcance e ressalva importante
O resultado de completude é **restrito ao referencial COM e ao processo (L+L\to T+L)**, com dispersões lineares e as espécies indicadas. Como o meio define um referencial preferencial e as velocidades (a,b) são distintas, não se pode invocar invariância de Lorentz para concluir que todo espalhamento com momento total não nulo seja equivalente ao caso COM.

Portanto, ainda existe uma questão genuína: estudar o setor de momento total não nulo, no qual as magnitudes incidentes não precisam ser iguais e a transferência pode adquirir graus de liberdade adicionais. Esta etapa não tenta resolver esse setor.

## 6. Verificação simbólica
O script `verificadores/verificar_completude_cinematica_com_etapa116.py` verifica:
- conservação exata de momento e energia;
- dispersões das pernas finais;
- identidade fechada para (D_L);
- mudança para (u=1-\cos\theta);
- degenerescência da derivada angular em (\theta=0).

A execução simbólica foi realizada nesta sessão. O script foi publicado, mas não se afirma execução em GitHub Actions/CI.

## 7. Literatura metodológica
A redução a momento total nulo e a parametrização por módulo e ângulo relativo são cinemática padrão de espalhamento de dois corpos. Para a interpretação de limites on-shell e fatorização, mantêm-se como referências metodológicas:
- S. Badger et al., “On-Shell Techniques for Tree-Level Amplitudes”, *Scattering Amplitudes in Quantum Field Theory*, LNP 1021 (2024), DOI: https://doi.org/10.1007/978-3-031-46987-9_2.
- A. Brandhuber, J. Plefka e G. Travaglini, “The SAGEX review on scattering amplitudes Chapter 1: Modern fundamentals of amplitudes”, *J. Phys. A* 55 (2022) 443002, DOI: https://doi.org/10.1088/1751-8121/ac8254.

As referências não substituem a análise específica do modelo, nem sustentam reivindicação de originalidade.

## 8. Classificação
- **Demonstrado:** ((\rho,\theta)) parametriza todo o setor COM do processo (L+L\to T+L) especificado; (D_L=-2a^2r\rho^2u), (u=1-\cos\theta).
- **Demonstrado com ressalva de coordenadas:** o zero é linear em (u\geq0), mas quadrático em (\theta); (u\sim\theta^2/2) não é difeomorfismo local em (\theta=0).
- **Em aberto:** cinemática de momento total não nulo, soma dos canais/polarizações e classificação física da singularidade da amplitude total.
- **Não afirmado:** que o comportamento COM determine todo o espaço de fase, ou que a singularidade seja um polo físico universal.

## 9. Próximo passo
Construir a parametrização on-shell no referencial do meio com momento total não nulo, sem impor momentos incidentes iguais e opostos. Calcular o Jacobiano das restrições de conservação e verificar se a superfície (D_L=0) passa a ter uma direção transversal regular.
