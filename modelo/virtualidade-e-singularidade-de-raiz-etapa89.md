# Etapa 89 — virtualidade longitudinal e singularidade de raiz

## Objetivo

Reparametrizar o limite colinear (c\to1^-) da amplitude (LL\to TL_t) pela virtualidade do modo longitudinal interno. A etapa 88 mostrou que um vértice se anula como (s=\sqrt{1-c^2}), o outro tende a constante não nula e o denominador se anula como (s^2). Aqui verificamos a relação exata entre o denominador e (1-c).

Mantemos o benchmark das etapas 81–88:
\[
c_T^2=43/45,\qquad c_L^2=13/15,\qquad
r=\frac{2c_L}{c_T+c_L},\qquad s=\sqrt{1-c^2}.
\]

## Identidade exata da virtualidade

No canal (t), com (Q=-(k_0+k_2)), (k_0=(1,0,0)) e (k_2=-r(c,s,0)), temos
\[
|Q|^2=1+r^2-2rc,\qquad
\Omega_t=-c_L+c_Tr.
\]
O denominador do propagador longitudinal é
\[
D_{L,t}=\Omega_t^2-c_L^2|Q|^2.
\]
A simplificação algébrica exata fornece
\[
\boxed{
D_{L,t}(c)=
\left(\frac{169}{5}-\frac{13\sqrt{1677}}{15}\right)(1-c).
}
\]
Definindo a virtualidade positiva no lado (c<1) por
\[
\Delta_L=-D_{L,t},\qquad
\alpha=\frac{13\sqrt{1677}}{15}-\frac{169}{5}>0,
\]
resulta
\[
\boxed{\Delta_L=\alpha(1-c).}
\]
Como (s^2=(1-c)(1+c)), obtemos também a identidade exata
\[
\boxed{s^2=\frac{1+c}{\alpha}\Delta_L.}
\]
Logo, no limite colinear,
\[
s\sim\sqrt{\frac{2\Delta_L}{\alpha}}.
\]

## Reexpressão da amplitude

Da etapa 88:
\[
\mathcal M_{t,L}\sim\frac{C}{s},\qquad
C=\frac{56416}{135}-\frac{53728\sqrt{1677}}{5265}.
\]
Portanto,
\[
\boxed{
\mathcal M_{t,L}\sim
C\sqrt{\frac{\alpha}{2}}\,\Delta_L^{-1/2}
}
\]
e, equivalentemente,
\[
\boxed{
\lim_{c\to1^-}\sqrt{\Delta_L}\,\mathcal M_{t,L}
=C\sqrt{\frac{\alpha}{2}}.
}
\]
O coeficiente é finito e não nulo no benchmark. A dependência (Delta_L^{-1/2}) decorre da combinação entre a linha interna que se aproxima da camada de massa e o zero linear em (s) de um dos vértices cúbicos.

## Interpretação e limites

**Demonstrado algebricamente no benchmark:** a virtualidade é exatamente proporcional a (1-c); a variável angular transversal satisfaz (s\propto\sqrt{\Delta_L}) perto do limite; e a contribuição longitudinal da amplitude de árvore cresce como (Delta_L^{-1/2}).

Isso esclarece a natureza matemática da não analiticidade nessa parametrização, mas não decide se ela corresponde a uma singularidade observável. Uma mudança de variável não remove a divergência; apenas explicita sua lei. Tampouco prova que o limite seja acessível como processo físico com estados normalizáveis, nem que a seção de choque integrada divirja.

**Não demonstrado:** regularização por largura/autoenergia, cancelamento por outros diagramas ou canais, comportamento de pacotes de onda, unitariedade perto da configuração colinear e persistência fora do benchmark.

Também não se deve concluir que o fator (s) seja um artefato de base: esta etapa não constrói o tensor de amplitude antes da contração com as polarizações externas. Essa questão permanece aberta para a etapa seguinte.

## Verificação reproduzível

O verificador usa SymPy e testa a identidade exata de (D_{L,t}), a relação entre (s^2) e (Delta_L), e a reconstrução do coeficiente assintótico usando os limites fatorizados da etapa 88.

Arquivo: `verificadores/verificar_virtualidade_raiz_etapa89.py`.

## Classificação

- **Demonstrado:** identidade exata (\Delta_L=\alpha(1-c)) no benchmark.
- **Demonstrado:** lei assintótica (\mathcal M_{t,L}\propto\Delta_L^{-1/2}) para a contribuição longitudinal considerada.
- **Não demonstrado:** interpretação observável, cancelamentos, regularização dinâmica e unitariedade.
- **Questão aberta:** regularidade do tensor de amplitude antes da projeção nas polarizações físicas.
