# Etapa 106 — identidade contínua de supressão cúbica no ramo ajustado

## 1. Resultado principal

A reconstrução simbólica foi feita com (b=c_T) indeterminado, não por amostragem. Mantivemos
\[
c_L=\frac1{\sqrt3},\quad c_2=-c_1,\quad
g=\frac{c_1q^2}{\ell Z}
=\frac{\sqrt3(3b^2-1)^2}{36\sqrt3b^2+96b-12\sqrt3},
\]
e (q=\ell=Z=1), no ramo (1/\sqrt3<b<1).

A amplitude completa foi reconstruída a partir do gerador da etapa 54, incluindo contato quártico, trocas (s,t,u), modos internos L/T e projeção transversal física. O resultado simbólico fatoriza identicamente:
\[
\boxed{
\mathcal M_t(s;b)=s^3\sqrt{1-s^2}\,R(s^2,b),
}
\]
onde (R(x,b)) é uma função racional em (x=s^2) e (b). Tanto o numerador quanto o denominador de (R), vistos como polinômios em (x), têm grau no máximo dois. Seus coeficientes exatos estão impressos e verificados pelo script desta etapa.

Isto demonstra a fatoração para o parâmetro contínuo (b), não apenas para os cinco valores da etapa 105.

## 2. Regularidade frontal para todo o ramo

O denominador (D(x,b)) de (R) satisfaz
\[
D(0,b)=9(3b^2-1)^5H(b),
\]
onde
\[
H(b)=81\sqrt3b^9+1323b^8+2856\sqrt3b^7+9096b^6
+4578\sqrt3b^5+1862b^4-688\sqrt3b^3
-288b^2+69\sqrt3b-9.
\]
Introduzindo (t=b-1/\sqrt3), obtém-se
\[
\begin{aligned}
H(t+1/\sqrt3)={}&81\sqrt3t^9+2052t^8+7356\sqrt3t^7
+43704t^6+52128\sqrt3t^5\\
&+114976t^4+\frac{154112\sqrt3}{3}t^3
+39936t^2+\frac{16384\sqrt3}{3}t+\frac{8192}{9}.
\end{aligned}
\]
Todos os coeficientes são positivos. Logo (H(b)>0) para (b>1/\sqrt3), e também (3b^2-1>0). Portanto
\[
\boxed{D(0,b)>0\quad\text{para todo }1/\sqrt3<b<1.}
\]
Para cada (b) no ramo existe, assim, uma vizinhança frontal na qual (R) é regular. Não afirmamos que o denominador não tenha zeros em ângulos finitos.

## 3. Coeficiente cúbico

A identidade simbólica também verifica
\[
\lim_{s\to0}\frac{\mathcal M_t(s;b)}{s^3}=C_3(b),
\]
com (C_3(b)) exatamente igual à expressão da etapa 100. Em particular, como a etapa 100 fatorou o polinômio restante em potências de (b-1/\sqrt3) com coeficientes positivos, (C_3(b)>0) no ramo aberto considerado.

Portanto, a amplitude não apenas é (O(s^3)): seu termo cúbico é não nulo em todo o intervalo.

## 4. Conclusão

**Demonstrado simbolicamente no ramo especificado:**
\[
\boxed{\mathcal M_t(s;b)=C_3(b)s^3+O(s^5),\qquad
C_3(b)>0,\quad 1/\sqrt3<b<1.}
\]
A forma racional completa fornece ainda a identidade (s^3\sqrt{1-s^2}R(s^2,b)).

## 5. Limitações

- O resultado vale para a família uniparamétrica ajustada, com (q=\ell=Z=1); a escala global pode ser restaurada por dimensionalização, mas não investigamos aqui todas as normalizações.
- Não prova regularidade do denominador para todo ângulo (0<s<1); apenas (D(0,b)>0) em todo o ramo.
- Não se estende automaticamente a perturbações fora da superfície ajustada, outros canais, loops ou outras amplitudes.
- Não demonstra unitariedade, estabilidade gravitacional completa ou validade da EFT até seu cutoff.

A supressão cúbica é uma propriedade exata desta amplitude de árvore na família ajustada, não evidência observacional de um mecanismo nano-oscilatório.
