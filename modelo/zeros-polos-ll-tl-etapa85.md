# Etapa 85 — certificação de zeros e polos do canal LL→TL_t

## Objetivo

Certificar as raízes reais do numerador e denominador da amplitude coplanar da etapa 84, no intervalo físico (c=\cos\theta\in[-1,1]).

A amplitude é
\[
\mathcal M_t(c)=\frac{32c}{236925\sqrt{1-c^2}}\frac{P_{10}(c)}{Q_6(c)},
\]
com (P_{10},Q_6\in\mathbb Q(\sqrt{1677})[c]), definidos integralmente no documento da etapa 84.

## Resultado certificado

O verificador SymPy usa contagem exata de raízes reais (sequência de Sturm sobre o corpo algébrico (\mathbb Q(\sqrt{1677}))) e encontra:
\[
N_{[-1,1]}(P_{10})=0,\qquad
N_{[-1,1]}(Q_6)=0.
\]
Além disso,
\[
\gcd(P_{10},Q_6)=1.
\]

Como (P_{10}(0)\ne0) e (Q_6(0)\ne0), o fator explícito (c) mostra que o único zero da amplitude no intervalo aberto é
\[
\boxed{c=0\quad(\theta=\pi/2).}
\]
Não há polo interno proveniente de (Q_6), nem cancelamento polinomial oculto.

## Limites colineares

Nos extremos (c=\pm1), tanto (P_{10}) como (Q_6) são não nulos. Portanto, o fator
\[
(1-c^2)^{-1/2}
\]
não é cancelado: a expressão diverge quando (c\to\pm1).

Isso não deve ser descartado como simples polo do polinômio (Q_6). É uma divergência de limite colinear na amplitude escrita nesta base e requer investigação física e cinemática própria. Não afirmamos que seja uma singularidade física observável; pode envolver a parametrização/polarização ou a validade do benchmark.

## Classificação

**Demonstrado algebricamente:** ausência de zeros de (P_{10}) e (Q_6) em ([-1,1]), coprimalidade, zero único (c=0) no interior e não cancelamento do fator colinear.

**Em aberto:** interpretação e regularização/limite físico de (c\to\pm1), e certificação dos demais blocos da matriz angular.

Não se reivindicam ondas parciais, unitariedade ou completude da matriz (9\times9).
