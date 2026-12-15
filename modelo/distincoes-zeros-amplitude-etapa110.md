# Etapa 110 — auditoria conceitual dos zeros da amplitude

## 1. Pergunta

O segundo cancelamento encontrado na etapa 109 pode ser classificado como zero oculto, zero soft ou zero cinemático no sentido empregado na literatura de amplitudes?

## 2. Auditoria das definições

A literatura distingue zeros de amplitudes em configurações cinemáticas especiais, limites soft e restrições impostas por simetrias e relações entre acoplamentos. Esses conceitos não são intercambiáveis.

O verificador da etapa 109 usa n(eps)=(sqrt(1-eps²),eps,0) e projeta a amplitude na polarização transversal física. Logo, eps parametriza a variação angular da configuração. Não é, por definição, o invariante de Mandelstam s, nem o momento soft de uma perna externa.

## 3. Releitura rigorosa das etapas 108–109

No corte fixado na etapa 108, os coeficientes da expansão angular satisfazem M0(p)=M2(p)=0 e M1(p)=A p²+B p. A etapa 109 seleciona o segundo zero não trivial p* de M1 e verifica, na amplitude reconstruída, que M0=M1=M2=M4=M6=0, com M3, M5 e M7 não nulos.

A conclusão correta é: **no corte de parâmetros e na parametrização angular implementados, a primeira potência angular não nula é cúbica em p=p*.** Isso não demonstra que a amplitude se anule em uma configuração cinemática inteira, que exista um teorema soft ou que o ponto seja estável sob variações dos demais parâmetros.

## 4. Escudos encontrados na literatura

A nota literatura/zeros-de-amplitudes-e-limites-soft.md registra trabalhos sobre hidden zeros, decomposições diagramáticas e soft bootstrap: Huang, Yang e Zhou (2025); Zhou (2025); Cheung et al. (2015); Cheung et al. (2017); De Angelis (2022). São antecedentes metodológicos e conceituais. Não demonstram que o cancelamento calculado neste projeto seja novo, nem que seja equivalente aos zeros tratados nesses artigos.

## 5. Classificação epistemológica

**Demonstrado:** a interpretação angular de eps decorre diretamente da parametrização codificada no verificador; a classificação dos coeficientes nas etapas 108–109 é válida para a fatia e o canal declarados.

**Conjectura:** o segundo ponto de ajuste pode corresponder a uma subvariedade de cancelamento quando outros parâmetros forem liberados. A etapa 109 não estabelece isso.

**Em aberto:** determinar a codimensão do conjunto de cancelamentos; variar simultaneamente b, p e cL; testar estabilidade do zero sob mudanças de cinemática; reconstruir a amplitude em invariantes independentes; estudar outros canais e correções quânticas.

## 6. Próxima tarefa

Liberar pelo menos um parâmetro adicional e calcular a condição de continuação do zero, sem presumir que a raiz isolada em p permaneça cúbica. Antes disso, auditar a independência das variáveis cinemáticas e a regularidade dos denominadores no ponto estudado.

## 7. Limites

Nenhuma inferência é feita sobre unitariedade, estabilidade completa, validade física até o cutoff, compatibilidade cosmológica ou existência de oscilações métricas nanométricas. A análise permanece no nível de uma amplitude de árvore de um canal e de uma parametrização específica.
