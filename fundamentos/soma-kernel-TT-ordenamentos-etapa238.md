# Soma dos ordenamentos do kernel TT — Etapa 238

## 1. Pergunta e convenções

A Etapa 237 mostrou que, para as tríades não colineares genéricas no setor planar embutido em 3D, ambos os ordenamentos são TT-ativos e têm a mesma contração geométrica. Agora somamos os dois canais de slots distintos sem presumir que seus fatores lapse–shift sejam iguais.

Mantemos:
\[
B_{\mathbf g\mathbf r\mathbf s}
=-\frac{a}{4\kappa}C_{\mathbf g\mathbf s}
\alpha_{\mathbf r}\chi_{\mathbf s},
\qquad
\mathbf g+\mathbf r+\mathbf s=0.
\]
Para \(\mathbf g=\mathbf p+\mathbf q\), os dois canais são
\[
(\mathbf r,\mathbf s)=(-\mathbf p,-\mathbf q),
\qquad
(-\mathbf q,-\mathbf p).
\]
Na polarização linear real escolhida na Etapa 237,
\[
C^+_{\mathbf g,-\mathbf p}
=C^+_{\mathbf g,-\mathbf q}
=:C_{pq}
=\frac{|\mathbf p\times\mathbf q|^2}
{\sqrt2|\mathbf p+\mathbf q|^2}.
\]

## 2. Soma ordenada no representante \(\mathbf g\)

A soma correta dos dois ordenamentos é
\[
\boxed{
B^{TT}_{\mathbf g,\mathrm{slots}}
=-\frac{a}{4\kappa}C_{pq}
\left(
\alpha_{-\mathbf p}\chi_{-\mathbf q}
+\alpha_{-\mathbf q}\chi_{-\mathbf p}
\right).
}
\]
O fator geométrico comum pode ser colocado em evidência, mas os dois produtos dinâmicos permanecem separados. Em geral,
\[
\alpha_{-\mathbf p}\chi_{-\mathbf q}
\ne
\alpha_{-\mathbf q}\chi_{-\mathbf p}.
\]
Assim, a soma não é duas vezes um único ordenamento. A simetria aparece somente na expressão já somada: trocar simultaneamente os rótulos \(p\leftrightarrow q\) apenas permuta os dois termos.

## 3. Aplicação das restrições escalares

Usando as relações das Etapas 226 e 232,
\[
\alpha_{\mathbf k}=A_kQ_{\mathbf k},\qquad
\chi_{\mathbf k}=K_k
\left(\dot{\bar\phi}\dot Q_{\mathbf k}
+W_kQ_{\mathbf k}\right),
\]
com
\[
A_k=\frac{\kappa\dot{\bar\phi}}{2H},\quad
K_k=\frac{\kappa a^2}{2Hk^2},\quad
W_k=V_\phi+\frac{\kappa V\dot{\bar\phi}}H,
\]
e usando a realidade \(Q_{-k}=Q_k^*\), obtemos
\[
\boxed{
B^{TT}_{\mathbf g,\mathrm{slots}}
=-\frac{aC_{pq}}{4\kappa}
\left[
A_pK_q Q_{\mathbf p}^{*}
(\dot{\bar\phi}\dot Q_{\mathbf q}^{*}+W_qQ_{\mathbf q}^{*})
+
A_qK_p Q_{\mathbf q}^{*}
(\dot{\bar\phi}\dot Q_{\mathbf p}^{*}+W_pQ_{\mathbf p}^{*})
\right].
}
\]
A expressão preserva as duas histórias temporais independentes. Mesmo quando \(|p|=|q|\), não se pode apagar um termo: as amplitudes e derivadas modais continuam sendo variáveis independentes.

## 4. Inclusão do par conjugado

Pela realidade de Fourier da Etapa 233, o par de saída \(\mathbf g,-\mathbf g\) contribui
\[
\boxed{
B^{TT}_{\mathrm{real}}
=B^{TT}_{\mathbf g,\mathrm{slots}}
+\left(B^{TT}_{\mathbf g,\mathrm{slots}}\right)^*
=2\operatorname{Re}B^{TT}_{\mathbf g,\mathrm{slots}}.
}
\]
O fator 2 é exclusivamente da inclusão do conjugado quando se escolhe um representante da órbita. Não há outro fator 2 pela troca dos slots. Se a soma original percorre a rede completa, os conjugados já estão incluídos e não se multiplica novamente.

A contração geométrica é real nesta base linear. A realidade do funcional completo decorre do pareamento dos coeficientes modais e de \(\dot h_{-g}=\dot h_g^*\), não de declarar real cada canal isolado.

## 5. Valores geométricos de controle

| Configuração | \(C_{pq}\) |
|---|---:|
| 90°, \(p=(2,0),q=(0,1)\) | \(4/(5\sqrt2)\) |
| 45°, \(p=(2,0),q=(1,1)\) | \(2/(5\sqrt2)\) |

Logo a soma dinâmica dos dois slots é ponderada pelo mesmo fator TT em cada geometria, mas com pesos geométricos diferentes.

## 6. Verificação simbólica

O verificador SymPy testa:
- os coeficientes TT exatos de 90° e 45°;
- retenção dos dois produtos ordenados;
- invariância da soma sob troca conjunta dos rótulos;
- relação conjugada \(F+F^*=2\operatorname{Re}F\);
- substituição das restrições sem perder os termos \(\dot Q_p\) e \(\dot Q_q\);
- ausência de simetria que autorize reduzir a soma a duas vezes um canal.

## 7. Classificação e limites

**Demonstrado para a tríade genérica planar:** soma algébrica dos dois ordenamentos TT-ativos; forma reduzida após as restrições; relação correta com o par conjugado; distinção entre fator de conjugação e troca de slots.

**Em aberto:** soma sobre toda a rede e sua medida/normalização de Fourier; modos coincidentes e auto-conjugados; modo tensorial homogêneo; combinação com os demais blocos ADM; comparação da fonte tensorial total com a variação da ação reduzida; compatibilidade FLRW global.

Esta etapa não demonstra equivalência das ações ADM e variacional completas e não fornece previsão observável.

## 8. Reprodução

`python verificadores/soma-kernel-TT-ordenamentos-etapa238.py`.
