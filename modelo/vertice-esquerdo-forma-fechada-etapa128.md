# Etapa 128 — forma fechada do vértice esquerdo na curva de polos

## 1. Estado inicial

Branch \`main\`; HEAD inicial verificado: \`7b2d56dd0d7a6f48dc51f8148df74385f0360ba4\`. Foram relidos os artefatos da Etapa 127 e a expressão cúbica implementada no verificador.

Objetivo: reduzir simbolicamente o vértice esquerdo sobre a curva longitudinal degenerada e explicar o início cúbico observado na reta \(c_1+c_2=0\).

## 2. Configuração

Mantemos
\[
\mathbf q=Q(\cos\delta,\sin\delta),\qquad
\mathbf s=\lambda(\delta)\mathbf q,\qquad
\mathbf q_{\rm int}=(1-\lambda)\mathbf q.
\]
A conservação de energia dá
\[
b|\mathbf r|=a(P+Q-\lambda Q).
\]
No vértice esquerdo, as pernas são \(p=(-P,0)\), \(-r\) transversal no plano e \(q_{\rm int}\) longitudinal, com as convenções de polarização já fixadas nas etapas anteriores.

## 3. Redução simbólica on-shell

A soma simetrizada dos dois operadores cúbicos, reduzida usando a relação on-shell acima, resulta em
\[
\boxed{
V_L(\delta)=
-\frac{4iPQb}{a}\,
\sin\delta\,(\lambda-1)(P+Q\lambda-Q)
\left[
-2a^2c_1+2a^2c_2\cos\delta-a^2c_2
-2c_1\cos\delta-3c_2\cos\delta
\right].
}
\]
A expressão é exata para a configuração declarada, não uma expansão em \(\delta\). O verificador simbólico parte dos vetores, frequências e polarizações e impõe a conservação de energia somente ao final.

Para \(a^2=1/3\), simplifica-se a
\[
\boxed{
V_L(\delta)=
\frac{4iPQb}{3a}\,
\sin\delta\,(\lambda-1)(P+Q\lambda-Q)
\left[(6\cos\delta+2)c_1+(7\cos\delta+1)c_2\right].
}
\]

## 4. Reta \(c_1+c_2=0\): fatorização angular exata

Tomando \(c_2=-c_1\), ainda com \(a^2=1/3\),
\[
\boxed{
V_L(\delta)=
\frac{4iPQb\,c_1}{3a}\,
\sin\delta\,(1-\cos\delta)
(\lambda(\delta)-1)(P+Q\lambda(\delta)-Q).
}
\]
Assim, o início cúbico não é um cancelamento numérico acidental. É consequência da identidade angular
\[
\sin\delta(1-\cos\delta)
=\frac{\delta^3}{2}+O(\delta^5)
\]
e da regularidade analítica de \(\lambda(\delta)\), garantida pelo teorema da função implícita na vizinhança considerada.

A expansão principal é
\[
V_L(\delta)=
\frac{2iPQb\,c_1}{3a}
(\lambda_0-1)(P+Q\lambda_0-Q)\,\delta^3
+O(\delta^4),
\]
onde
\[
\lambda_0=\frac{a(P+Q)-b(P-Q)}{Q(a+b)}.
\]
Como \(\lambda'(0)=0\), a primeira correção de \(\lambda\) é quadrática; não altera o coeficiente cúbico.

## 5. Recuperação do número publicado

Para
\[
a=1/\sqrt3,\quad b=4/5,\quad P=1,\quad Q=7/10,\quad(c_1,c_2)=(1,-1),
\]
\[
\lambda_0=-\frac{569}{161}+\frac{400\sqrt3}{161}.
\]
O coeficiente cúbico é
\[
\frac{2iPQb}{3a}(\lambda_0-1)(P+Q\lambda_0-Q)
=-0.1251878271384870771952901467\ldots\,i,
\]
reproduzindo a Etapa 126.

## 6. Interpretação e limites

- O início cúbico do vértice esquerdo na reta especial decorre de um fator angular exato \(\sin\delta(1-\cos\delta)\).
- Na mesma reta, a Etapa 127 provou \(V_R\equiv0\) para o canal e as polarizações declarados. Portanto \(N_L=V_LV_R\equiv0\) ao longo dessa curva, independentemente da ordem de anulação de \(V_L\).
- Fora da reta especial, a expressão fechada permite estudar os zeros do vértice esquerdo sem confundir o cancelamento de um vértice com o zero cinemático do denominador.
- Não se conclui regularidade da amplitude total: contato, canais cruzados, outros estados internos/externos e loops exigem análise própria.

## 7. Classificação

**Demonstrado simbolicamente:** fórmula on-shell exata para \(V_L\) na configuração declarada.

**Demonstrado simbolicamente:** para \(a^2=1/3\) e \(c_2=-c_1\), o vértice contém o fator angular exato \(\sin\delta(1-\cos\delta)\), implicando início cúbico quando os fatores restantes são regulares.

**Verificado exatamente e numericamente:** o coeficiente cúbico no ponto de referência reproduz o resultado anterior.

**Em aberto:** classificação dos zeros de \(V_L\) fora da reta especial; amplitude total na reta especial; outros canais/polarizações e correções de loop.

**Não afirmado:** regularidade global, universalidade em toda a EFT ou originalidade bibliográfica.

## 8. Próxima etapa

Estudar os zeros do vértice esquerdo para \(c_1+c_2\ne0\), identificar as direções angulares e relações EFT que anulam \(V_L\), e confrontá-los com a condição de não anulação de \(V_R\).