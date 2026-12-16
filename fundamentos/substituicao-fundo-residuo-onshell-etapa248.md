# Substituição explícita do fundo no resíduo on-shell — Etapa 248

## 1. Pergunta e escopo

A Etapa 247 isolou, depois da decomposição pelas EOM escalares, um resto que contém o monômio \(\dot Q_p\dot Q_q\). Agora aplicamos as equações de fundo do escalar canônico minimamente acoplado, incluindo as derivadas temporais dos coeficientes. O objetivo é decidir se o resto pode desaparecer como identidade on-shell.

Adotamos \(\kappa=M_{\rm Pl}^{-2}>0\), \(u=\dot{\bar\phi}\), \(H\ne0\), e \(p^2,q^2>0\). Não fixamos um potencial particular.

## 2. Equações de fundo e restrições

\[
3H^2=\kappa\left(\frac{u^2}{2}+V\right),\quad
\dot H=-\frac{\kappa u^2}{2},\quad
\dot u+3Hu+V_\phi=0.
\]
Assim,
\[
V=\frac{3H^2}{\kappa}-\frac{u^2}{2},\qquad
V_\phi=-\dot u-3Hu.
\]
Com \(A=\kappa u/(2H)\), \(K_k=\kappa a^2/(2Hk^2)\) e \(W_k=V_\phi+\kappa Vu/H\), o fundo implica \(W_k=W\), independente do modo:
\[
\boxed{W=-\dot u-\frac{\kappa u^3}{2H}}.
\]
Defina
\[
C=AK_0=\frac{\kappa^2a^2u}{4H^2},\quad
K_0=\frac{\kappa a^2}{2H},\quad
S=\frac1{p^2}+\frac1{q^2}.
\]
Então
\[
c_1=\frac{Cu}{q^2},\quad c_3=\frac{Cu}{p^2},\quad d=CWS.
\]

## 3. Derivadas temporais completas

Usando \(\dot a=Ha\), Raychaudhuri e Klein–Gordon:
\[
\frac{\dot C}{C}=L
=2H+\frac{\dot u}{u}+\frac{\kappa u^2}{H}.
\]
A derivada de \(W\) requer \(V_{\phi\phi}\), que não deve ser omitido:
\[
\ddot u=\frac{3\kappa}{2}Hu^3-3H\dot u-V_{\phi\phi}u,
\]
\[
\boxed{
\dot W=3H\dot u+V_{\phi\phi}u
-\frac{3\kappa u^3}{2}
-\frac{3\kappa u^2\dot u}{2H}
-\frac{\kappa^2u^5}{4H^2}.
}
\]
Portanto
\[
\dot c_1=Lc_1,\quad \dot c_3=Lc_3,\quad
\dot d=CS(LW+\dot W).
\]
A massa efetiva dos modos não é aproximada. Da ação quadrática canônica registrada no projeto:
\[
M_Q^2=V_{\phi\phi}
-\frac{\kappa}{a^3}\frac{d}{dt}\left(\frac{a^3u^2}{H}\right)
\]
ou, usando Raychaudhuri,
\[
\boxed{
M_Q^2=V_{\phi\phi}
-\kappa\left(3u^2+\frac{2u\dot u}{H}
+\frac{\kappa u^4}{2H^2}\right).
}
\]
Logo \(\Omega_k^2=k^2/a^2+M_Q^2\).

## 4. Resto após impor formalmente as EOM

Na base da Etapa 247, o resto on-shell é
\[
R=R_{11}\dot Q_p\dot Q_q+
R_{01}Q_p\dot Q_q+
R_{10}Q_q\dot Q_p+
R_{00}Q_pQ_q,
\]
com
\[
\boxed{R_{11}=
\frac{\kappa^2a^2u^2}{4H^2}
\left(\frac1{p^2}+\frac1{q^2}\right)}.
\]
Os outros coeficientes, sem esconder as derivadas de fundo, são:
\[
R_{01}=c_1(L-4H)+d,\qquad
R_{10}=c_3(L-4H)+d,
\]
\[
R_{00}=CS(LW+\dot W-HW)
-c_1\Omega_q^2-c_3\Omega_p^2.
\]
Estas expressões já incorporam a derivação temporal de \(A,K,W\) e a massa efetiva canônica.

Para as tríades usadas:
- 90°: \(p^2=4,q^2=1\), \(R_{11}=5\kappa^2a^2u^2/(16H^2)\);
- 45°: \(p^2=4,q^2=2\), \(R_{11}=3\kappa^2a^2u^2/(16H^2)\).

Se \(\kappa>0\), \(a^2>0\), \(H^2>0\), \(p^2,q^2>0\) e \(u\ne0\), então \(R_{11}>0\). As EOM de segunda ordem fixam as acelerações, mas deixam \(Q_p,Q_q,\dot Q_p,\dot Q_q\) como dados iniciais independentes. Portanto esse coeficiente não pode ser cancelado por \(R_{01},R_{10},R_{00}\) como identidade em todos os dados iniciais.

**Resultado central:** o resto não desaparece on-shell genericamente. Esta conclusão é mais forte que a observação de que os coeficientes são “não conhecidos”: o coeficiente de \(\dot Q_p\dot Q_q\) é explícito, positivo e não nulo no domínio declarado.

## 5. Limites da conclusão

- Isso exclui a identidade \(HP-\dot P=0\) para todos os pares de soluções escalares genéricas nas duas tríades.
- Não exclui cancelamento com outros blocos da ação total, redefinições de campo admissíveis ou termos de fronteira depois de reconstruído o funcional completo.
- Não prova inequivalência das ações completas nem refuta compatibilidade FLRW do modelo.
- Em pontos com \(u=0\), as restrições e a parametrização usadas podem degenerar; não extrapolamos o resultado para esses pontos.
- O resultado é para as duas geometrias de controle, não para toda a rede de Fourier.

## 6. Verificação

O verificador SymPy testa:
1. redução de \(W\) pelas três equações de fundo;
2. derivadas de \(C,W,d\), incluindo \(V_{\phi\phi}\);
3. expressão fechada de \(R_{11}\) e seus valores nas tríades;
4. coeficientes mistos do resto;
5. equivalência das formas da massa efetiva usando Raychaudhuri;
6. razões geométricas dos momentos.

**Classificação:** a persistência do coeficiente \(R_{11}\) é demonstrada analiticamente e verificada simbolicamente. A equivalência funcional total continua em aberto.

## 7. Reprodução

\`python verificadores/substituicao-fundo-residuo-onshell-etapa248.py\`
