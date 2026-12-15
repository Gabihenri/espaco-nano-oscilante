# Expansão explícita dos contratermos adiabáticos de densidade e pressão

**Modelo:** campo escalar livre, massivo e minimamente acoplado em FLRW plano.  
**Convenção:** \(ds^2=a^2(-d\eta^2+d\mathbf x^2)\), \(v_k=a\varphi_k\), \(c=\hbar=1\).  
**Objetivo:** separar os kernels de subtração nas ordens adiabáticas 0, 2 e 4. Não é ainda a integral renormalizada completa.

## 1. Frequência WKB

\[
\omega_k^2=k^2+m^2a^2,\qquad \mathcal H=a'/a.
\]
A frequência é \(W_k=\omega_k+W_k^{(2)}+W_k^{(4)}+\cdots\), com
\[
W_k^{(2)}=-\frac{a''}{2a\omega_k}
-\frac{\omega_k''}{4\omega_k^2}
+\frac{3(\omega_k')^2}{8\omega_k^3},
\]
\[
W_k^{(4)}=-\frac{(W_k^{(2)})^2}{2\omega_k}
-\frac{(W_k^{(2)})''}{4\omega_k^2}
+\frac{\omega_k''W_k^{(2)}}{4\omega_k^3}
+\frac{3\omega_k'(W_k^{(2)})'}{4\omega_k^3}
-\frac{3(\omega_k')^2W_k^{(2)}}{4\omega_k^4}.
\]

Introduzimos abreviações:
\[
A_k=\mathcal H+\frac{\omega_k'}{2\omega_k},\qquad
B_k=\frac{(W_k^{(2)})'}{2\omega_k}
-\frac{\omega_k'W_k^{(2)}}{2\omega_k^2},
\qquad C_k=\frac{k^2}{3}+m^2a^2.
\]

## 2. Densidade espectral

Escreva \(\rho=\int_0^\infty dk\,\rho_k\). O fator comum radial e o fator \(1/2\) do tensor estão incorporados em
\[
\mathcal N_k=\frac{k^2}{4\pi^2a^4}.
\]
A expansão consistente é:
\[
\rho_k^{(0)}=\mathcal N_k\,\omega_k,
\]
\[
\rho_k^{(2)}=\mathcal N_k\,\frac{A_k^2}{2\omega_k},
\]
\[
\rho_k^{(4)}=\mathcal N_k\left[
\frac{(W_k^{(2)})^2}{2\omega_k}
+\frac{A_kB_k}{\omega_k}
-\frac{A_k^2W_k^{(2)}}{2\omega_k^2}
\right].
\]

## 3. Pressão espectral

Escreva \(p=\int_0^\infty dk\,p_k\). A média isotrópica fornece o termo \(k^2/3\):
\[
p_k^{(0)}=\mathcal N_k\,\frac12\left(\omega_k-\frac{C_k}{\omega_k}\right),
\]
\[
p_k^{(2)}=\mathcal N_k\left[
\frac{W_k^{(2)}}2\left(1+\frac{C_k}{\omega_k^2}\right)
+\frac{A_k^2}{2\omega_k}
\right],
\]
\[
p_k^{(4)}=\mathcal N_k\left[
\frac{W_k^{(4)}}2\left(1+\frac{C_k}{\omega_k^2}\right)
-\frac{C_k(W_k^{(2)})^2}{2\omega_k^3}
+\frac{A_kB_k}{\omega_k}
-\frac{A_k^2W_k^{(2)}}{2\omega_k^2}
\right].
\]

A construção vem de
\[
|v_k^{\rm WKB}|^2=\frac1{2W_k},\qquad
|v_k'-\mathcal Hv_k|^2
=\frac{W_k^2+(\mathcal H+W_k'/2W_k)^2}{2W_k},
\]
expandindo cada produto e retendo somente graus adiabáticos 0, 2 e 4. Em particular, o termo \((W_k^{(2)})^2/(2\omega_k)\) da densidade é importante: o denominador é \(\omega_k\), não \(\omega_k^2\).

## 4. Conservação por ordem

A conservação para cada ordem é
\[
(\rho_k^{(n)})'+3\mathcal H(\rho_k^{(n)}+p_k^{(n)})=0,
\qquad n=0,2,4,
\]
quando os kernels são derivados e reexpandidos consistentemente. O verificador usa \(a(\eta)=\eta^2\), \(m=1\), \(\eta\in\{0.8,1.0,1.2\}\) e \(k\in\{3,8,16\}\), avaliando numericamente os resíduos por ordem com diferenciação de alta precisão.

Também testa a expansão: constrói uma família local em que \(a\) permanece fixo no ponto de avaliação e \(a'\), \(a''\) escalam como \(\lambda,\lambda^2\). A diferença entre o kernel WKB bruto e a soma explícita das ordens 0+2+4 deve ser \(O(\lambda^6)\). O teste mede essa lei para densidade e pressão.



## 4A. Resultados da CI final

A execução 49631082847 foi aprovada. Para \(a(\eta)=\eta^2\), \(m=1\), os resíduos de conservação de cada ordem (0, 2 e 4) foram avaliados em nove pares \((\eta,k)\), com \(\eta\in\{0.8,1.0,1.2\}\) e \(k\in\{3,8,16\}\). O maior resíduo absoluto dos termos entre parênteses, antes do fator comum \(k^2/(4\pi^2a^4)\), foi \(3.155\times10^{-30}\).

Na família local de escala de derivadas, a diferença entre os kernels WKB brutos e a expansão explícita 0+2+4 foi:

| \(\lambda\) | Resto da densidade | Resto da pressão |
|---:|---:|---:|
| 0,40 | \(4.648372\times10^{-9}\) | \(8.580781\times10^{-8}\) |
| 0,20 | \(1.053083\times10^{-10}\) | \(1.370959\times10^{-9}\) |
| 0,10 | \(1.772670\times10^{-12}\) | \(2.153884\times10^{-11}\) |
| 0,05 | \(2.819454\times10^{-14}\) | \(3.370033\times10^{-13}\) |

Ao reduzir \(\lambda\) pela metade no último intervalo, os restos diminuíram por fatores 62,873 e 63,913, respectivamente, próximos de \(2^6=64\). Isso confirma numericamente o resto de sexta ordem para o teste local escolhido.

A validação é específica ao fundo e à família de escala testados. Não constitui, sozinha, prova geral para qualquer FLRW nem substitui a derivação covariante e a integral regulada.

## 5. Interpretação e limites

A conservação por ordem é um teste interno importante, mas não substitui:
- integração em todo o espectro com um regulador comum;
- escolha de estado global e controle do infravermelho;
- remoção do regulador e fixação das ambiguidades finitas por condições de renormalização;
- cálculo de \(\langle T_{\mu\nu}\rangle_{\rm ren}\) e de sua retroação.

O campo escalar aqui é um sistema de referência. Não há ação microscópica estabelecida para o mecanismo nano-oscilante, nem prova de que ele gere energia escura. Não transferir automaticamente este tensor para a variável \(Q\) das perturbações cosmológicas com vínculos.

## 6. Referências

1. T. Sasaki, *Analytical Study on Cosmological Perturbations with Exact Solutions*, tese de doutorado, Hokkaido University (2020), Apêndice C. [DOI](https://doi.org/10.14943/doctoral.k13908).
2. “A massless scalar field in Robertson-Walker spacetimes: Adiabatic regularization and Green’s function”, *Chinese Physics C* 44 (2020), 095104. [DOI](https://doi.org/10.1088/1674-1137/44/9/095104).
3. S. Pla e E. Winstanley, *Physical Review D* 107 (2023). [DOI](https://doi.org/10.1103/PhysRevD.107.125004).

## 7. Próximo passo

Implementar uma integral espectral regulada com subtração explícita e uma prescrição infravermelha compatível com o estado escolhido. Só depois avaliar a conservação do tensor integrado e suas ambiguidades locais.
