# Etapa 111 — auditoria do polo longitudinal e correção da expansão

## 1. Pergunta

Antes de continuar o zero p*(b), a amplitude angular usada na Etapa 109 é analítica em eps=0? Sem regularidade, não se pode aplicar diretamente o teorema da função implícita nem interpretar coeficientes de potências positivas como os primeiros termos da amplitude.

## 2. Denominador longitudinal

A cinemática externa da Etapa 109 usa a direção n=(sqrt(1-eps²),eps,0), a=cL=1/sqrt(3), b=cT e r=2a/(a+b). No canal de troca (0,2)|(1,3), o momento interno é Q=-(k0+k2) e a frequência interna é Omega=-(w0+w2).

Como k0=ex, k2=-r n e w0=a, w2=-br, segue que

Q²=1+r²-2r sqrt(1-eps²),
Omega=br-a=a(1-r).

Portanto,

D_L=Omega²-a²Q²
=a²[(1-r)²-(1+r²-2r sqrt(1-eps²))]
=2a²r(sqrt(1-eps²)-1).

A expansão é

D_L=-a²r eps²-(a²r/4)eps⁴+O(eps⁶).

O propagador longitudinal é singular como eps^(-2), a menos que o numerador da amplitude completa cancele suficientemente esse comportamento.

## 3. Teste do numerador e resultado no segundo zero

Não basta inspecionar um diagrama isolado: a verificação foi feita sobre a amplitude completa, incluindo contato, todos os emparelhamentos de troca, modos longitudinais/transversais e projeção externa transversal, seguindo o código da Etapa 109.

Para o segundo zero algébrico p* registrado na Etapa 109, o coeficiente Laurentiano da amplitude completa é

C[-1]=lim(eps->0) eps Mt(eps,p*)
≈ -0.003506079348953650002512246 ≠ 0.

Logo,

Mt(eps,p*)=C[-1]/eps+O(1).

A série possui termo de Laurent negativo. A extração dos coeficientes de eps^0 a eps^7 não verificava a ausência desse termo e, portanto, não demonstrava que eps³ fosse a primeira potência não nula.

## 4. Corrigendum à Etapa 109

A afirmação “a amplitude começa em eps³ no segundo zero” está **retirada**. O que permanece demonstrado é apenas que o coeficiente formal M1(p) calculado no procedimento anterior possui um segundo zero algébrico p*. Isso não é suficiente para estabelecer um zero da amplitude regularizada.

A documentação da Etapa 109 foi atualizada com esta correção, e seu verificador agora exige o teste do coeficiente eps^(-1).

## 5. Escudo bibliográfico

Polos de propagadores internos e fatorização de amplitudes de árvore são propriedades gerais bem estabelecidas:

- S. Badger, J. Henn, J. C. Plefka et al., “On-Shell Techniques for Tree-Level Amplitudes”, capítulo em Scattering Amplitudes in Quantum Field Theory, Lecture Notes in Physics 1021 (2024), https://link.springer.com/chapter/10.1007/978-3-031-46987-9_2.
- A. Brandhuber, J. Plefka e G. Travaglini, “The SAGEX review on scattering amplitudes Chapter 1: Modern fundamentals of amplitudes”, Journal of Physics A 55 (2022) 443002, DOI 10.1088/1751-8121/ac8254.

A literatura explica o que um polo e seu resíduo significam em amplitudes consistentes. Não classifica automaticamente o polo deste ansatz específico.

## 6. Classificação epistemológica

**Demonstrado:** o denominador longitudinal se anula como eps²; o coeficiente Laurentiano da amplitude completa em p* é não nulo.

**Conjectura:** o ponto angular corresponde a uma configuração de fatorização que pode exigir tratar o resíduo ou escolher uma cinemática diferente.

**Em aberto:** determinar se o polo é físico ou espúrio; verificar todas as condições de fatorização e normalização; definir uma amplitude regular para a análise de continuação em b.

## 7. Próxima tarefa

Não calcular p*(b) a partir de uma expansão presumidamente regular. Primeiro investigar a origem do polo, os estados internos que contribuem para seu resíduo e a possibilidade de uma parametrização/canal alternativo sem esse polo. Somente então retomar a continuação do zero.

## 8. Limites

Nenhuma alegação de originalidade, estabilidade física, unitariedade completa, validade da EFT até o cutoff ou existência de oscilações nanométricas é feita.
