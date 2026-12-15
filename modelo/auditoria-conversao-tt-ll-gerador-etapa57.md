# Etapa 57 — auditoria independente da conversão \(TT\leftrightarrow LL\)

## 1. Objetivo

Recalcular a conversão transversal-longitudinal usando exclusivamente os vértices derivados pelo gerador simbólico da etapa 54. Os coeficientes publicados provisoriamente nas etapas 50–52 não são usados como entradas do cálculo; aparecem apenas como comparação final.

Benchmark:
\[
c_1=\frac12,\quad c_2=1,\quad
\Lambda_{\rm EFT}^4=100b,\quad Z=\frac9{10},
\]
\[
c_T^2=\frac{43}{45},\qquad c_L^2=\frac{13}{15}.
\]

## 2. Cinemática de energia comum

Para \(TT\to LL\), os modos transversais iniciais têm momento \(k\), enquanto os longitudinais finais têm momento \(p\). A conservação de energia dá:
\[
2c_Tk=2c_Lp,\qquad
\frac pk=\frac{c_T}{c_L}
=\sqrt{\frac{1677}{1755}}
=\frac{\sqrt{1677}}{39}
\simeq1.0500305245868.
\]
A verificação simbólica confirma \(c_Tk-c_Lp=0\).

No referencial escolhido:
- estados transversais iniciais: momentos \(\pm k\hat x\), polarizações \(\hat z\);
- estados longitudinais finais: momentos físicos \(\pm p\hat y\), polarizações paralelas aos momentos;
- nos vértices, as pernas finais são cruzadas, com momento e energia negativos e polarização física mantida.

O processo reverso \(LL\to TT\) é calculado separadamente, com os momentos iniciais e finais trocados e a mesma energia total.

## 3. Propagador e soma de modos

Em cada canal \(s,t,u\), o script gera o momento interno \(Q\) e a energia \(\Omega\), constrói uma base ortonormal longitudinal/transversal e soma:
\[
\mathcal M_{\rm troca}
=-\sum_{\lambda=L,T_1,T_2}
\frac{V_{3,L}^{(\lambda)}V_{3,R}^{(\lambda)}}
{\Omega^2-c_\lambda^2Q^2}.
\]
No canal \(s\), \(Q=0\). Nesse caso os três componentes internos são degenerados e a soma é feita numa base cartesiana completa, sem escolher um projetor longitudinal privilegiado.

## 4. Resultado \(TT\to LL\)

Em unidades \(k^4/b\):
\[
\mathcal M_c=-\frac{68456}{236925}
\simeq-0.28893531708347,
\]
\[
\mathcal M_s=0,
\]
\[
\mathcal M_t=\mathcal M_u
=-\frac{30976}{6725025}
\simeq-0.00460607953130.
\]
Portanto:
\[
\boxed{
\mathcal M_{TT\to LL}
=-\frac{5213128}{17485065}\frac{k^4}{b}
\simeq-0.29814747614607\frac{k^4}{b}.
}
\]

### Decomposição das trocas

A auditoria da base interna fornece, para cada um dos canais \(t,u\):
\[
(\mathcal M_L,\mathcal M_{T_1},\mathcal M_{T_2})
=\left(0,0,-\frac{30976}{6725025}\right)\frac{k^4}{b}.
\]
Ou seja, nesta configuração, a troca não nula é o modo transversal fora do plano de espalhamento. As componentes longitudinal e transversal no plano se anulam. Isso corrige qualquer leitura que atribuísse a troca não nula exclusivamente ao modo longitudinal.

## 5. Processo reverso e reciprocidade

O cálculo independente \(LL\to TT\), com energia total igual e módulos de momento correspondentes, produz:
\[
\mathcal M_c^{LL\to TT}=-\frac{68456}{236925}\frac{k^4}{b},
\]
\[
\mathcal M_t^{LL\to TT}
=\mathcal M_u^{LL\to TT}
=-\frac{30976}{6725025}\frac{k^4}{b},
\]
e
\[
\boxed{
\mathcal M_{LL\to TT}
=-\frac{5213128}{17485065}\frac{k^4}{b}.
}
\]
A igualdade entre os dois sentidos foi confirmada simbolicamente na convenção de fases e polarizações adotada. Ela é uma verificação de reciprocidade do cálculo árvore, não uma prova de unitariedade.

## 6. Verificação computacional

O script importa o gerador de vértices da etapa 54. Não usa os coeficientes finais como dados de entrada. Ele:
1. impõe a conservação de energia;
2. constrói contato quártico;
3. calcula trocas \(s,t,u\);
4. soma \(L,T_1,T_2\) em cada canal;
5. repete o cálculo no processo reverso;
6. verifica as frações racionais e a reciprocidade por asserts.

A execução SymPy terminou com código de saída zero. Todos os testes passaram.

## 7. Classificação e limites

**Reproduzido independentemente:** a amplitude \(TT\leftrightarrow LL\) a \(90^\circ\), no benchmark definido, incluindo contato, três canais e soma explícita dos modos internos.

**Corrigido/clarificado:** a troca não nula em \(t,u\) é carregada pelo modo transversal fora do plano, não pelo longitudinal.

**Ainda não demonstrado:** a matriz completa de estados de duas partículas, a base transversal simetrizada completa, amplitudes a ângulo genérico, projeção em ondas parciais, normalização completa de estados idênticos, unitariedade perturbativa, loops, cutoff físico e estabilidade com gravidade dinâmica.

Não se deve interpretar reciprocidade de uma única configuração como validação de toda a matriz de canais.

## 8. Próxima etapa

Construir as amplitudes com as duas polarizações transversais independentes e o estado misto simetrizado, primeiro a \(90^\circ\), depois como funções de \(\cos\theta\). A matriz deve ser construída apenas depois de fixar normalização de estados e fatores de fase-espaço.
