# Etapa 112 — condição on-shell, ordem do polo e critério de fatorização

## 1. Estado inicial e cautela de reprodutibilidade

HEAD consultado: 424eca134237e42004a56e9d931a9fecab7e16ec (main). A Etapa 111 e seu corrigendum estavam publicados.

A etapa 111 introduziu um verificador que calcula formalmente C[-1]=lim(eps->0) eps M_t(eps,p*) e registrou um valor decimal. Entretanto, o histórico disponível não contém log de execução independente desse script. Nesta etapa, o valor decimal é tratado como **resultado alegado pelo código, ainda não certificado por execução reproduzível**. O teste simbólico no arquivo não equivale, por si só, a evidência de que foi executado com sucesso.

Também é importante distinguir o coeficiente Laurentiano C[-1] do resíduo físico de um polo de propagador. Eles não são a mesma quantidade.

## 2. Condição on-shell exata

No canal longitudinal (0,2)|(1,3), a cinemática da etapa 109 define

a=cL, r=2a/(a+b), n=(sqrt(1-eps²),eps,0),
Q=-(k0+k2), Omega=-(w0+w2).

Com k0=(1,0,0), k2=-r n, w0=a e w2=-br,

Q²=1+r²-2r sqrt(1-eps²),
Omega=br-a=a(1-r).

O denominador longitudinal é

D_L=Omega²-a²Q²
=2a²r(sqrt(1-eps²)-1).

Logo

D_L=-a²r eps²-(a²r/4)eps⁴+O(eps⁶).

Em eps=0, Q²=(1-r)² e Omega=a(1-r), portanto

**Omega²-a²Q²=0 exatamente.**

O modo interno longitudinal está on-shell na configuração de referência. Isso é uma identidade cinemática demonstrada, independentemente do valor do resíduo.

## 3. O que significa o termo C[-1]

Se o comportamento alegado na etapa 111 for confirmado,

M_t(eps,p*)=C[-1]/eps+O(1),

então

D_L M_t = [-a²r eps²+O(eps⁴)] [C[-1]/eps+O(1)]
= -a²r C[-1] eps+O(eps²) -> 0.

Assim, **C[-1] diferente de zero não é um resíduo não nulo do polo simples em D_L**. O resíduo associado a esse canal deve ser testado por lim D_L M_t, não por lim eps M_t.

O resultado formal C[-1]/eps, se reproduzido, indica divergência na coordenada angular eps, mas o produto pelo denominador on-shell tende a zero. Não se deve classificar isso como polo físico com resíduo não nulo.

## 4. Consequência analítica

Para uma amplitude local de árvore, a estrutura padrão de fatorização é um polo simples no invariante/denominador do canal, com resíduo que se fatoriza em amplitudes menores. Badger et al. (2024) descrevem explicitamente propagadores internos on-shell, polos simples e fatorização em subamplitudes. Brandhuber, Plefka e Travaglini (2022) discutem limites colineares e sua fatorização universal.

Como D_L é proporcional a eps², um polo simples com resíduo finito e não nulo em D_L produziria comportamento da ordem eps^(-2), não eps^(-1). Um termo eps^(-1) pode corresponder a resíduo que se anula na configuração-limite, a uma dependência de raiz na base de polarização, ou a uma inconsistência de parametrização/normalização. A distinção exige calcular o resíduo covariante e verificar a analiticidade em invariantes independentes.

## 5. Testes necessários antes de classificar o polo

1. Calcular R_L=lim(eps->0) D_L(eps) M_t(eps,p*) exatamente, sem substituir o limite por C[-1].
2. Calcular separadamente o numerador de cada diagrama longitudinal antes da soma e verificar se a soma de resíduos coincide com a fatorização em dois vértices cúbicos on-shell.
3. Repetir com uma base de polarização interna regular e comparar o resultado da soma completa; a amplitude física não pode depender da escolha de base.
4. Reparametrizar a cinemática por uma variável invariante proporcional a D_L e verificar se a amplitude é meromorfa nela.
5. Conferir os outros canais e a convenção de todos os momentos internos, sinais dos propagadores e normalização dos estados.

## 6. Classificação epistemológica

**Demonstrado:** D_L=2a²r(sqrt(1-eps²)-1); o modo longitudinal interno está on-shell em eps=0; se M_t=C[-1]/eps+O(1), então D_L M_t tende a zero.

**Resultado ainda não certificado:** o valor numérico de C[-1] relatado na etapa 111, pois falta log de execução reproduzível do verificador atualizado.

**Conjectura:** a divergência angular de ordem eps^(-1) pode refletir a escolha de base/polarização ou um resíduo que se anula no limite, e não um polo simples com resíduo não nulo.

**Em aberto:** fatorização exata, independência da base interna, analiticidade em invariantes e origem da singularidade angular.

## 7. Decisão e próximo passo

Não aplicar o teorema da função implícita a p*(b), nem reivindicar polo físico ou espúrio. O próximo cálculo deve avaliar o resíduo R_L e comparar a soma de diagramas com a fatorização por vértices cúbicos on-shell. A continuação em b só será retomada depois dessa auditoria.

## 8. Referências — escudos bibliográficos

- S. Badger et al., “On-Shell Techniques for Tree-Level Amplitudes”, em *Scattering Amplitudes in Quantum Field Theory*, Lecture Notes in Physics 1021 (2024), cap. 2, pp. 53–93. DOI: https://doi.org/10.1007/978-3-031-46987-9_2. Discute polos simples de árvore e fatorização quando o propagador interno vai on-shell.
- A. Brandhuber, J. Plefka e G. Travaglini, “The SAGEX review on scattering amplitudes Chapter 1: Modern fundamentals of amplitudes”, *J. Phys. A* 55 (2022) 443002. DOI: https://doi.org/10.1088/1751-8121/ac8254. Revê limites soft/colineares e fatorização.

Essas referências são antecedentes metodológicos. Não estabelecem novidade nem classificam por si só o ansatz deste projeto.

## 9. Limites

Não se afirma originalidade, validade física global, estabilidade, unitariedade completa ou evidência experimental de oscilações nanométricas.
