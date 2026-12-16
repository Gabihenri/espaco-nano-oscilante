# Contagem de tríades de Fourier e multiplicidades — Etapa 234

## 1. Pergunta e escopo

A Etapa 233 estabeleceu a realidade de um par de canais sob inversão simultânea. Esta etapa conta explicitamente os canais ordenados para as configurações não colineares de 90° e 45° já usadas na reconstrução da Etapa 214, distinguindo inversão conjugada, troca dos slots escalares e coincidências de vetores de onda.

A contagem é combinatória e não substitui a soma completa dos kernels ADM ou da ação.

## 2. Convenção de soma

Preservamos a convenção da Etapa 214: modos escalares assinados {+p,-p,+q,-q}, modo tensorial g=±(p+q), e fechamento
\[
\mathbf g+\mathbf r+\mathbf s=0.
\]
Os canais são pares ordenados (r,s). Para p e q distintos e não colineares, a enumeração produz:
- para g=+(p+q), os canais (-p,-q) e (-q,-p);
- para g=-(p+q), os canais (+p,+q) e (+q,+p).

Portanto, há **quatro canais ordenados**, não dois.

## 3. Órbitas de simetria

A inversão conjugada particiona os quatro canais em **dois pares conjugados**. A troca dos slots também preserva o conjunto e não tem ponto fixo quando p≠q. As duas operações comutam neste conjunto e, juntas, geram uma única órbita de quatro canais.

Entretanto, a troca de slots não é uma simetria do integrando do bloco B:
\[
B_{\mathbf g\mathbf r\mathbf s}
\propto C_{\mathbf g\mathbf s}\alpha_{\mathbf r}\chi_{\mathbf s}.
\]
Após trocar r e s, mudam o modo que ocupa o lapse, o modo que ocupa o shift e a contração geométrica. Em geral,
\[
B_{\mathbf g\mathbf r\mathbf s}
\ne B_{\mathbf g\mathbf s\mathbf r}.
\]
Logo não se pode descartar um dos canais trocados e multiplicar o outro por dois, a menos que se derive primeiro um kernel explicitamente simetrizado que preserve a soma original.

## 4. Forma correta de agrupar a contribuição real

Escolha um representante de cada par conjugado. Para os dois canais de slots distintos, denote seus integrandos por L_rs e L_sr. A soma dos quatro canais é
\[
\boxed{
L_{\rm total}
=L_{rs}+L_{sr}+L_{rs}^{*}+L_{sr}^{*}
=2\operatorname{Re}(L_{rs}+L_{sr}).
}
\]
O fator 2 aparece porque cada canal tem seu conjugado na rede completa. Não se aplica um fator adicional de 2 pela troca de slots, nem um fator 1/2 sem redefinir de modo consistente a medida/soma da ação.

## 5. Coincidências e configurações especiais

A contagem quatro é válida somente para p≠q, com os quatro vetores assinados distintos, p+q≠0 e tensorial não nulo. Se p=q, a lista rotulada {+p,-p,+q,-q} contém apenas dois vetores físicos distintos; tratá-los como quatro entradas duplica modos. Se p=-q, a saída tensorial é o modo zero, fora do setor tensorial não homogêneo usado na análise. Casos de coincidência parcial e modos auto-conjugados requerem enumeração separada com a normalização da transformada e os fatores de volume explicitados.

A CI desta etapa verifica que a contagem genérica não deve ser extrapolada aos casos degenerados; ela não fixa os fatores de simetria destes últimos.

## 6. Verificação

O verificador enumera exatamente os vetores assinados para as geometrias 90° e 45°, aplica fechamento vetorial exato, identifica pares conjugados e a órbita gerada por conjugação e troca de slots. Também verifica simbolicamente que a soma dos quatro canais é 2 Re(L_rs+L_sr), que a troca de slots não preserva em geral o kernel ordenado B, e que a contagem genérica falha como regra quando os vetores coincidem.

## 7. Conclusões e limites

**Demonstrado combinatoriamente para as duas tríades não colineares genéricas:** quatro canais ordenados, dois pares conjugados, uma órbita de quatro elementos sob conjugação e troca, e a necessidade de manter os dois ordenamentos no kernel não simetrizado.

**Em aberto:** multiplicidades em tríades degeneradas, modo tensorial zero, soma sobre todos os vetores da rede, normalização global da ação Fourier e reconstrução completa da ação ADM com todas as permutações. Esta etapa não prova equivalência das fontes ADM e variacional nem compatibilidade FLRW global.

## 8. Reprodução

Executar python verificadores/contagem-triades-fourier-etapa234.py.
