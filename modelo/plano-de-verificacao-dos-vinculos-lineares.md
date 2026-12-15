# Verificação dos vínculos lineares — protocolo da etapa 16

## 1. Objetivo

Verificar se o modo axial proposto pode satisfazer simultaneamente:
- a restrição Hamiltoniana (componente 00);
- a restrição de momento (componente 0i);
- a equação espacial de traço;
- a equação espacial sem traço;
- a equação perturbada de Klein–Gordon.

## 2. Variáveis e fases

Usar uma única base real:
\[
\delta\chi=X(\eta)\cos(kx),\quad
\Phi=F(\eta)\sin(kx),\quad
\Psi=P(\eta)\sin(kx).
\]
A densidade tem fase seno e o fluxo tem fase cosseno. Não comparar amplitudes sem converter consistentemente a derivada espacial e a convenção de Fourier.

## 3. Fontes de matéria

Para o background triplo:
\[
\bar\rho=\frac{3q^2}{2a^2},\quad
\bar p=-\frac{q^2}{2a^2},\quad
\bar\rho+\bar p=\frac{q^2}{a^2}.
\]
Para a perturbação axial:
\[
\delta\rho=-\frac{qkX}{a^2}\sin(kx),\qquad
\delta p=\frac{qkX}{3a^2}\sin(kx),
\]
\[
\delta T_{0x}=qX'\cos(kx).
\]
A tensão anisotrópica deve ser projetada na mesma convenção usada na equação traceless.

## 4. Equações métricas

Na convenção Euclid/Ma–Bertschinger para o gauge Newtoniano:
\[
k^2F+3\mathcal H(F'+\mathcal HP)
=-4\pi Ga^2\delta\rho_k,
\]
\[
k^2(F'+\mathcal HP)
=4\pi Ga^2(\bar\rho+\bar p)\theta_k,
\]
\[
F''+\mathcal H(P'+2F')
+(2\mathcal H'+\mathcal H^2)P
+\frac{k^2}{3}(F-P)=4\pi Ga^2\delta p_k,
\]
\[
k^2(F-P)=12\pi Ga^2(\bar\rho+\bar p)\pi_k.
\]
A amplitude complexa de \(\theta_k\) deve ser derivada de \(\delta T^0{}_i\) ou \(\delta T_0{}^i\) com índices e sinais explícitos; não se deve inferi-la apenas de \(\delta T_{0x}\).

## 5. Critério de aprovação

A solução só será considerada consistente se:
1. todas as equações tiverem a mesma convenção de índices e Fourier;
2. as restrições 00 e 0i forem satisfeitas em um instante inicial;
3. a evolução preservar essas restrições;
4. a identidade de Bianchi e a conservação de energia-momento forem satisfeitas;
5. a Klein–Gordon perturbada incluir o termo \(-q\partial_I(\Psi-\Phi)\).

Se o conjunto de equações não fechar, deve-se localizar a incompatibilidade antes de qualquer integração numérica.

## 6. Estado

O termo métrico na Klein–Gordon foi derivado. A redução condicional usando a equação traceless foi escrita. O teste simultâneo dos vínculos permanece pendente; nenhuma solução completa ou estabilidade foi reivindicada.
