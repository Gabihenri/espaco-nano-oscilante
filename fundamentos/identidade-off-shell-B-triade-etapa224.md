# Identidade off-shell completa de \(B\) na tríade de Fourier — Etapa 224

## 1. Objetivo

Estender a auditoria de um canal bilinear para a soma completa usada pelo kernel variacional da Etapa 214. A questão é se a diferença entre a derivada temporal calculada sem EOM e a derivada on-shell pode ser escrita, sem ajuste, como combinação das EOM dos modos que ocupam o slot de shift.

## 2. Convenções preservadas

A reconstrução da Etapa 215 usa, para cada tripla ordenada \(\mathbf g+\mathbf r+\mathbf s=0\),

\[
B_{\mathbf g\mathbf r\mathbf s}
=-\frac{a^3}{\kappa}\alpha_{\mathbf r}
\,\mathrm{tr}(T_{\mathbf g}S_{\mathbf s}),\qquad
T_{\mathbf g}=\frac{e}{4},\qquad
S_{\mathbf s}=\frac{\mathbf s\mathbf s}{a^2}\chi_{\mathbf s}.
\]

A derivada é

\[
\dot B_{\mathbf g\mathbf r\mathbf s}
=-\frac{a^3}{\kappa}\left[
(3H\alpha_{\mathbf r}+\dot\alpha_{\mathbf r})
\mathrm{tr}(T_{\mathbf g}S_{\mathbf s})
+\alpha_{\mathbf r}\mathrm{tr}(T_{\mathbf g}\dot S_{\mathbf s})
\right],
\]

com

\[
\dot S_{\mathbf s}
=\frac{\mathbf s\mathbf s}{a^2}
(\dot\chi_{\mathbf s}-2H\chi_{\mathbf s}).
\]

O lapse é \(\alpha_{\mathbf r}=\kappa\dot{\bar\phi}Q_{\mathbf r}/(2H)\). Sua derivada temporal não requer a aceleração de \(Q_{\mathbf r}\). Já a derivada de \(\chi_{\mathbf s}\), obtida da restrição de shift, contém \(\dot{\bar\phi}\ddot Q_{\mathbf s}\).

## 3. Separação exata da EOM

Defina

\[
\mathcal E_s=\ddot Q_s+3H\dot Q_s+
\left(\frac{s^2}{a^2}+M_Q^2\right)Q_s.
\]

Como a única ocorrência de \(\ddot Q_s\) em \(\dot\chi_s\) é multiplicada por
\(\kappa a^2\dot{\bar\phi}/(2Hs^2)\), temos

\[
\left.\dot\chi_s\right|_{\rm off}
-\left.\dot\chi_s\right|_{\rm on}
=\frac{\kappa a^2\dot{\bar\phi}}{2Hs^2}\mathcal E_s.
\]

Consequentemente,

\[
\boxed{
\Delta_{\rm off-on}\dot B
=-\sum_{\mathbf g+\mathbf r+\mathbf s=0}
\frac{a^3}{\kappa}\alpha_{\mathbf r}
\frac{e_{ij}s_is_j}{4a^2}
\frac{\kappa a^2\dot{\bar\phi}}{2Hs^2}
\mathcal E_s
}
\]

ou, simplificando os fatores comuns,

\[
\boxed{
\Delta_{\rm off-on}\dot B
=-\sum_{\mathbf g+\mathbf r+\mathbf s=0}
\frac{a^3\alpha_{\mathbf r}\dot{\bar\phi}}
{8Hs^2}
(e_{ij}s_is_j)\mathcal E_s.
}
\]

A soma é sobre os mesmos modos assinados e triplas ordenadas usados na reconstrução da ação. A expressão não contém coeficientes ajustados. O sinal decorre da convenção \(B=-a^3\alpha\,\mathrm{tr}(TS)/\kappa\).

## 4. Verificação de fechamento das tríades

O verificador SymPy enumera os modos \(\pm\mathbf p,\pm\mathbf q\) e os tensores \(\mathbf g=\pm(\mathbf p+\mathbf q)\), impondo exatamente \(\mathbf g+\mathbf r+\mathbf s=0\). Para ambas as configurações de teste, a enumeração produz quatro canais ordenados. Em cada canal, o termo off-shell adicional é linear na EOM do modo que ocupa o slot \(\mathbf s\), o shift.

A identidade completa não exige impor \(\mathcal E_s=0\) para simplificar a expressão. Ao impor todas as EOM, a diferença se anula.

## 5. Resultado e escopo

**Demonstrado simbolicamente para a estrutura de \(B\) reconstruída nas Etapas 214–215:** a diferença entre \(\dot B\) off-shell e on-shell é uma soma explícita de termos proporcionais às EOM dos modos no slot de shift. Não aparece uma EOM independente do modo no slot de lapse, pois \(\dot\alpha\) é determinado pela restrição de lapse sem usar \(\ddot Q\).

**Ainda não demonstrado:** que o resíduo total \(\Delta_0\) das fontes ADM e variacional seja cancelado por essa correção; que os blocos estáticos \(A\) coincidam off-shell; ou que a diferença completa seja uma combinação das EOM de todos os campos mais uma divergência total. A conclusão se restringe ao bloco \(B\), à convenção de polarização e à tríade de Fourier examinada.

## 6. Próxima etapa

Comparar o bloco estático \(A\) das duas formulações sem impor as EOM escalares, identificando termo a termo quais diferenças vêm das restrições lapse/shift, das equações de fundo ou de integração por partes. Só depois combinar a auditoria de \(A\) com a identidade off-shell de \(\dot B\).
