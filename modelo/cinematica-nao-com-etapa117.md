# Etapa 117 — cinemática on-shell com momento total não nulo

## 1. Estado inicial
Branch `main`; HEAD verificado: `92b0e99c89f5a0b168ca338045808b7afdf422ba`. Foram relidas as Etapas 114–116. Esta etapa deixa o COM e formula o setor de momento total não nulo no referencial preferencial do meio.

## 2. Parametrização sem impor momentos incidentes iguais
Considere o processo físico (L(p)+L(q)\to T(r)+L(s)), em duas dimensões espaciais, com dispersões lineares positivas
[
\omega_L(k)=a|k|,\qquad \omega_T(k)=b|k|,\qquad a,b>0,\ a\ne b.
]
Fixados os momentos incidentes (p,q\in\mathbb R^2\setminus\{0\}), defina
[
K=p+q,\qquad E=a(|p|+|q|).
]
Conservação de momento determina (r=K-s). Conservação de energia reduz-se a uma única equação para o vetor final longitudinal (s\):
[
F(s;K,E):=b|K-s|+a|s|-E=0.
]
Esta é uma curva de nível em (\mathbb R^2_s), e não uma condição de centro de momento. Não se impôs (q=-p), nem igualdade dos módulos incidentes.

## 3. Regularidade da curva final
Fora dos pontos (s=0) e (s=K), o gradiente é
[
\nabla_sF=a\frac{s}{|s|}-b\frac{K-s}{|K-s|}.
]
Pela desigualdade triangular reversa,
[
|\nabla_sF|\geq |a-b|>0.
]
Logo, para velocidades distintas, a curva de soluções é regular em todos os pontos em que ambas as pernas finais têm momento não nulo. Isso fornece uma coordenada local tangencial genuína para variar o espalhamento com (p,q) fixos. Os pontos degenerados (s=0) ou (s=K) correspondem a uma perna final de momento nulo e devem ser excluídos do domínio de dispersão usado aqui.

## 4. Contagem de graus de liberdade
Há quatro componentes reais nos momentos incidentes ((p,q)). Para cada par incidente fixo, as duas componentes de (s) obedecem a uma equação escalar regular, restando uma dimensão de soluções finais; (r) fica determinado pela conservação de momento. Portanto, antes de remover a rotação global, o espaço cinemático genérico tem dimensão cinco. Removendo uma rotação comum, a dimensão é quatro. A dilatação comum é uma simetria de escala, não uma nova restrição cinemática; ao tomar quociente por ela, restam três parâmetros adimensionais.

No COM, (K=0), a equação reduz-se a ( (a+b)|s|=E), fixando o módulo final e deixando apenas o ângulo. O caso não- COM possui graus de liberdade adicionais que não podem ser eliminados pela análise das Etapas 114–116.

## 5. Denominador longitudinal no canal escolhido
Na convenção de todas as pernas entrando,
[
k_0=p,\quad k_1=q,\quad k_2=-r,\quad k_3=-s,
]
[
\omega_0=a|p|,\quad \omega_1=a|q|,\quad
\omega_2=-b|r|,\quad \omega_3=-a|s|.
]
Para a partição ((0,2)|(1,3)), a transferência interna é
[
Q=-(p-r)=r-p=K-s-p=q-s,
\qquad
\Omega=-(a|p|-b|r|)=b|r|-a|p|.
]
Assim,
[
D_L(p,q,s)=(b|K-s|-a|p|)^2-a^2|q-s|^2,
]
com (s) restrito à curva (F(s;K,E)=0).

Esta expressão coloca o problema correto em coordenadas não-COM. Ainda não calculamos, nesta etapa, os zeros de (D_L) sobre a curva, nem a derivada tangencial (dD_L/d\tau). Portanto não afirmamos que o zero seja simples, nem que haja uma direção transversal regular para (D_L=0).

## 6. O que foi demonstrado e o que permanece em aberto
**Demonstrado:** para (a\ne b), a condição de conservação de energia define uma curva final regular em (s), sempre que os dois momentos finais são não nulos; a parametrização não pressupõe COM nem igualdade dos momentos incidentes. A contagem genérica de dimensões é cinco antes de remover rotação e quatro após essa remoção.

**Em aberto:** localizar zeros de (D_L) na curva não-COM; determinar se existem zeros simples ao longo da coordenada tangencial; avaliar (N_L) nesses zeros e testar divisibilidade local; incluir todos os canais e polarizações e verificar cancelamentos.

**Não afirmado:** que a singularidade encontrada no COM persista fora dele, que seja polo físico, ou que a amplitude total diverja.

## 7. Verificação algébrica
O verificador `verificadores/verificar_cinematica_nao_com_etapa117.py` confere simbolicamente a expressão do gradiente e a identidade
[
|a u-b v|^2-(a-b)^2=2ab(1-u\cdot v)\geq0
]
para vetores unitários (u,v), que implica ( |a u-b v|\geq|a-b| ). A desigualdade é estrita como limite inferior positivo quando (a\ne b). A execução do script nesta sessão não equivale a CI; não se afirma execução no GitHub Actions.

## 8. Literatura metodológica
A parametrização usa conservação de energia e momento e geometria de superfícies de nível, ferramentas padrão em cinemática de espalhamento. Para a distinção entre espaço de fase, limites de propagador e fatorização, permanecem como referências metodológicas as revisões já indicadas:
- S. Badger et al., “On-Shell Techniques for Tree-Level Amplitudes”, *Scattering Amplitudes in Quantum Field Theory*, LNP 1021 (2024), DOI: https://doi.org/10.1007/978-3-031-46987-9_2.
- A. Brandhuber, J. Plefka e G. Travaglini, “The SAGEX review on scattering amplitudes Chapter 1: Modern fundamentals of amplitudes”, *J. Phys. A* 55 (2022) 443002, DOI: https://doi.org/10.1088/1751-8121/ac8254.

Não foi feita nesta etapa uma auditoria bibliográfica exaustiva sobre a EFT específica ou sobre a singularidade em questão; nenhuma reivindicação de originalidade é feita.

## 9. Próximo passo
Escolher dados incidentes não-COM admissíveis e resolver (F=0) juntamente com (D_L=0). Em seguida, calcular o Jacobiano restrito à curva e testar se (dD_L/d\tau\ne0). Só após encontrar um zero admissível deve-se avaliar o numerador (N_L) e sua ordem de anulação.
