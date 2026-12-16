# Decomposição EOM e auditoria de fronteira do resíduo — Etapa 247

## 1. Objetivo

A Etapa 246 encontrou, nas duas tríades de controle,
\[
\Delta_{\rm nd}^{90}=\frac{4\sqrt2}{5a^2}(HP-\dot P),\qquad
\Delta_{\rm nd}^{45}=\frac{2\sqrt2}{5a^2}(HP-\dot P),
\]
com \(P=\alpha_p\chi_q+\alpha_q\chi_p\). Esta etapa substitui as restrições lineares no objeto \(P\), decompõe \(\dot P-HP\) em termos proporcionais às EOM e um resto de primeira ordem, e verifica a dependência da conclusão sobre fronteira em relação à medida temporal.

## 2. Pullback de P

Com
\[
\alpha_k=AQ_k,\quad A=\frac{\kappa\dot{\bar\phi}}{2H},\qquad
\chi_k=K_k(\dot{\bar\phi}\dot Q_k+W_kQ_k),
\]
\[
K_k=\frac{\kappa a^2}{2Hk^2},\qquad
W_k=V_\phi+\frac{\kappa V\dot{\bar\phi}}H,
\]
temos
\[
P=c_1Q_p\dot Q_q+c_3Q_q\dot Q_p+dQ_pQ_q,
\]
onde
\[
c_1=AK_q\dot{\bar\phi},\quad
c_3=AK_p\dot{\bar\phi},\quad
d=A(K_qW_q+K_pW_p).
\]
Para os vetores comóveis usados nas etapas anteriores:
- 90°: \(p^2=4,\ q^2=1\), portanto \(K_q/K_p=4\);
- 45°: \(p^2=4,\ q^2=2\), portanto \(K_q/K_p=2\).
Não se identificam \(c_1\) e \(c_3\) entre si.

## 3. Decomposição exata pelas EOM

Defina
\[
\mathcal E_k=\ddot Q_k+3H\dot Q_k+\Omega_k^2Q_k,
\qquad \Omega_k^2=k^2/a^2+M_Q^2.
\]
Então, para funções de fundo \(c_1,c_3,d\), a identidade algébrica é:
\[
\begin{aligned}
\dot P-HP={}&c_1Q_p\mathcal E_q+c_3Q_q\mathcal E_p
+(c_1+c_3)\dot Q_p\dot Q_q\\
&+(\dot c_1+d-4Hc_1)Q_p\dot Q_q\\
&+(\dot c_3+d-4Hc_3)Q_q\dot Q_p\\
&+(\dot d-Hd-c_1\Omega_q^2-c_3\Omega_p^2)Q_pQ_q.
\end{aligned}
\]
A primeira linha contém as contribuições explicitamente proporcionais às EOM. As linhas restantes formam um resto que não é eliminado apenas pela substituição \(\mathcal E_p=\mathcal E_q=0\), a menos que relações adicionais entre as funções de fundo sejam provadas.

A identidade é uma decomposição de polinômios nos jatos independentes. Não se usa a EOM para derivar o resíduo; as EOM aparecem somente como uma mudança de base para classificar seus termos.

## 4. Fronteira: a medida importa

Como \(\dot a=Ha\),
\[
HP-\dot P=-a\frac{d}{dt}\left(\frac Pa\right).
\]
Logo, para \(\Delta=C_g a^{-2}(HP-\dot P)\):
\[
a^n\Delta
=-C_g a^{n-1}\frac{d}{dt}\left(\frac Pa\right)
=\frac{d}{dt}(-C_g a^{n-2}P)
+C_g(n-1)Ha^{n-2}P.
\]
Consequências:
- com medida temporal \(a\,dt\) (\(n=1\)), a densidade é uma derivada total;
- com medida \(a^3dt\) (\(n=3\)), sobra um termo bulk \(2C_gHaP\), além da fronteira;
- portanto não se pode declarar que o resíduo é apenas uma fronteira sem especificar a medida e a normalização da ação.

A identidade não determina por si só qual medida corresponde ao funcional de origem. Isso depende da derivação variacional ADM completa e da normalização modal dos termos comparados.

## 5. Verificação simbólica

O verificador SymPy testa:
1. decomposição exata de \(\dot P-HP\) em termos EOM e resto;
2. persistência dos coeficientes de primeira ordem após impor formalmente \(\mathcal E_p=\mathcal E_q=0\);
3. identidade diferencial \(HP-\dot P=-a\,d(P/a)/dt\);
4. decomposição para medida geral \(a^n\), incluindo os casos \(n=1\) e \(n=3\);
5. razão 2:1 dos prefatores geométricos das tríades 90° e 45°.

## 6. Classificação

**Demonstrado:** pullback de \(P\) sob as restrições lineares; decomposição algébrica do operador \(\dot P-HP\) em termos EOM e resto; identidade ponderada de fronteira para medida geral \(a^n dt\).

**Não demonstrado:** anulação do resto usando as equações de fundo específicas; equivalência das ações completas; que a medida efetiva do resíduo seja \(a\,dt\) ou \(a^3dt\); extensão às demais tríades da rede Fourier.

**Em aberto:** substituir explicitamente \(A,K_k,W_k\) e suas derivadas pelas equações de fundo, testar se os coeficientes do resto podem se anular para o perfil cosmológico adotado, e recuperar a medida temporal diretamente da ação ADM modal antes de concluir equivalência por fronteira.

## 7. Reprodução

\`python verificadores/decomposicao-EOM-fronteira-etapa247.py\`
