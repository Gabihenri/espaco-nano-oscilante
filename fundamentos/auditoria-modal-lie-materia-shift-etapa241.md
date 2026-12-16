# Auditoria modal pareada: Lie do shift e matéria–shift — Etapa 241

## 1. Objetivo e convenções

Esta etapa coloca lado a lado dois blocos: o termo geométrico quadrático L_beta E_ij da equação ADM (Etapa 204) e o vértice matéria–shift a phidot gamma_ij partial_j chi partial_i Q da ação cúbica (Etapa 200). O objetivo é fixar seus núcleos projetados e a normalização de cada rota; não se pressupõe identidade entre eles.

Usamos modos exp(i p.x), g=p+q diferente de zero, beta^i_p=i p_i chi_p/a^2 e
E^(1)_ij,p=p_i p_j chi_p-a^2 H alpha_p delta_ij.
A polarização e_ij(g) é simétrica, transversal e sem traço.

## 2. Núcleo geométrico de Lie

O coeficiente ordenado do par (p,q) é
L_ij(p,q)=-(p.q/a^2) chi_p E^(1)_ij,q
-(q_j q_k/a^2) chi_q E^(1)_ik,p
-(q_i q_k/a^2) chi_q E^(1)_kj,p.
A amplitude projetada é L_e(p,q)=e_ij(g)L_ij(p,q).

A convolução completa percorre os pares ordenados permitidos. A soma contém L_ij(p,q)+L_ij(q,p), mas os termos não são idênticos em geral: lapse e shift aparecem em slots diferentes. A parcela linear 2H partial_i partial_j chi continua anulada pela projeção TT; isso não elimina os produtos quadráticos.

## 3. Núcleo variacional matéria–shift

A parcela da ação é
S_m-sh=int dt d^3x a phidot gamma_ij partial_j chi partial_i Q.
Para o canal ordenado chi_p Q_q e polarização unitária, a derivada funcional local projetada tem coeficiente
F_e^(m-sh)(p,q)=-a phidot e_ij(g) p_i q_j chi_p Q_q.
O sinal negativo vem de i^2=-1. O canal trocado é chi_q Q_p, não uma cópia automática. A soma respeita campos distintos e a rede de Fourier real; não se introduz fator dois sem explicitar órbita conjugada e convenção de amplitude.

Na convenção cossenoidal da Etapa 240, para cada bloco e sob a mesma polarização/perfil, F_k=2A. A fonte variacional modal é 8 kappa a^-3 A=4 kappa a^-3 F_k. A contribuição geométrica entra pela normalização 2 a^-2 J_TT. A comparação exige converter cada bloco para sua própria fonte antes de formar resíduo.

## 4. Confronto e limites

O verificador constrói o projetor TT do modo de saída, contrai o núcleo geométrico ordenado e o núcleo matéria–shift ordenado, e testa simetria, transversalidade, traço nulo e sinais de Fourier. São avaliados canais distintos chi_p Q_q e chi_q Q_p.

O pareamento é uma auditoria de kernels, não uma igualdade. L_e depende de chi e alpha por E^(1) e pela geometria do shift; F_e depende de phidot, chi e Q. Uma relação só pode surgir depois de inserir restrições, derivar todos os blocos extrínsecos/geométricos e aplicar a regra da cadeia funcional preservando termos temporais e fronteiras.

## 5. Classificação

- Derivado: expressão ordenada projetada do termo de Lie e expressão ordenada projetada do vértice matéria–shift.
- Verificado simbolicamente: estrutura TT dos canais de controle, sinal i^2=-1 e distinção dos canais com campos diferentes.
- Não demonstrado: igualdade entre bloco Lie e bloco matéria–shift; igualdade entre fontes completas ADM e variacional; equivalência off-shell ou on-shell da soma não direta.
- Em aberto: construir o funcional modal completo A_shift+A_grav-dot B e o lado geométrico J_Lie+J_ext com todos os canais, restrições e fronteiras na mesma base.

Não se usam EOM escalares nesta etapa. As diferenças EOM-proporcionais da Etapa 229 não são removidas nem combinadas com os coeficientes estáticos C_11. Compatibilidade FLRW global, estabilidade não linear, backreaction e previsões nanométricas permanecem fora do escopo.

## 6. Reprodução

Executar: python verificadores/auditoria-modal-lie-materia-shift-etapa241.py
