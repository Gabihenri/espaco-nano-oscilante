# Termo de ordem δ^(3/2) da expansão local da dobra C1 (γ = 0,03)

**Data:** 16/12/2026  
**Estado:** protocolo registrado; CI pendente.

## Objetivo

Estimar o próximo coeficiente da forma normal
\[
\Omega_\pm-\Omega_c=\pm C\delta^{1/2}+D\delta
\pm E\delta^{3/2}+O(\delta^2)
\]
e verificar se a inclusão de \(E\) melhora a aproximação das raízes diretas de \(F(\varepsilon,\Omega)=0\).

## Método e ressalva

O coeficiente \(E\) será estimado por ajuste assintótico das raízes numéricas em oito amplitudes pequenas, impondo os coeficientes \(C,D\) já homologados. Ajusta-se também os termos seguintes \(G\delta^2\) e \(H\delta^{5/2}\) para reduzir viés de truncagem. Três configurações de integração permitem avaliar estabilidade numérica.

Este procedimento **não** constitui ainda uma derivação analítica de \(E\) por sensibilidades variacionais de quarta ordem. O resultado será identificado como coeficiente empírico assintótico.

A validação compara aproximações de um, dois e três termos em seis amplitudes até \(10^{-4}\), dois ramos, com resíduos de \(F\) e identidade de Liouville.


## Resultados homologados — CI 49834462495

A execução aprovou o verificador no commit de workflow `90dc21e2bc100b8a722aa5af3ae5fc0e86b7b371` (job `153550970118`).

### Estimativa do coeficiente

Três configurações DOP853 forneceram:
- configuração 1: \(E=9,525885120124\times10^{-2}\);
- configuração 2: \(E=9,525490475395\times10^{-2}\);
- configuração 3: \(E=9,525584305972\times10^{-2}\).

Adota-se provisoriamente a estimativa da configuração mais estrita:
\[
\boxed{E_{\rm assint}=0,09525584305972.}
\]
A dispersão relativa máxima entre as três estimativas foi \(3,158\times10^{-5}\). O ajuste também estimou \(G\) e \(H\), mas estes são parâmetros auxiliares e não foram promovidos a coeficientes homologados da série.

### Comparação das expansões

Foram avaliadas seis amplitudes, dois ramos e três configurações (36 raízes):
- erro absoluto máximo da expansão de dois termos: \(9,608344\times10^{-8}\);
- erro absoluto máximo da expansão de três termos: \(8,275994\times10^{-10}\);
- ganho no erro absoluto máximo: fator \(116,099\);
- erro relativo máximo normalizado pelo semilargura: dois termos \(1,678274\times10^{-4}\), três termos \(1,445555\times10^{-6}\);
- dispersão máxima das raízes entre configurações: \(2,642331\times10^{-14}\);
- erro máximo de Liouville: \(4,552\times10^{-15}\).

Em toda a faixa testada até \(\delta=10^{-4}\), a expansão de três termos reduziu substancialmente o erro. Em particular, no maior valor testado, o erro relativo máximo caiu de aproximadamente \(1,68\times10^{-4}\) para \(1,45\times10^{-6}\).

### Interpretação e limites

O termo \(E\delta^{3/2}\) é empiricamente consistente e melhora a aproximação em cerca de 116 vezes na métrica de erro absoluto máximo desta amostra. A estabilidade entre tolerâncias sustenta a robustez numérica do ajuste, mas **não** transforma \(E\) em derivada analítica exata: ainda falta derivar a expressão de \(E\) por expansão de Taylor completa de \(F\) ou por sensibilidades variacionais de ordem suficiente.

A faixa até \(10^{-4}\) é uma faixa testada, não raio de convergência. O resultado permanece restrito ao modelo C1 com amortecimento \(\gamma=0,03\), sem inferência direta sobre FLRW ou equivalência ADM.


## Derivação simbólica auditável da fórmula de E

Para \(s=\sqrt{\delta}\), escreva
\[
x=\Omega-\Omega_c=\sigma Cs+Ds^2+\sigma Es^3+O(s^4),
\qquad \sigma\in\{-1,+1\}.
\]
A expansão de Taylor de \(F(\varepsilon_c+s^2,\Omega_c+x)\) até ordem \(s^4\), usando as condições de dobra \(F=F_\Omega=0\), fornece:

- ordem \(s^2\): \(F_\varepsilon+\tfrac12F_{\Omega\Omega}C^2=0\);
- ordem \(s^3\): \(F_{\varepsilon\Omega}+F_{\Omega\Omega}D+\tfrac16F_{\Omega\Omega\Omega}C^2=0\);
- ordem \(s^4\):
\[
F_{\Omega\Omega}CE
+\frac12F_{\Omega\Omega}D^2
+F_{\varepsilon\Omega}D
+\frac12F_{\varepsilon\varepsilon}
+\frac12F_{\varepsilon\Omega\Omega}C^2
+\frac12F_{\Omega\Omega\Omega}C^2D
+\frac1{24}F_{\Omega\Omega\Omega\Omega}C^4=0.
\]

Portanto, a expressão analítica necessária é
\[
\boxed{
E=-\frac{
\tfrac12F_{\Omega\Omega}D^2
+F_{\varepsilon\Omega}D
+\tfrac12F_{\varepsilon\varepsilon}
+\tfrac12F_{\varepsilon\Omega\Omega}C^2
+\tfrac12F_{\Omega\Omega\Omega}C^2D
+\tfrac1{24}F_{\Omega\Omega\Omega\Omega}C^4
}{F_{\Omega\Omega}C}.
}
\]
A expansão simbólica foi conferida termo a termo. Note que \(F_\Omega=0\) no ponto crítico, eliminando o termo linear em \(x\). Para substituir a estimativa empírica por uma determinação variacional, ainda será necessário calcular \(F_{\varepsilon\Omega\Omega}\) e \(F_{\Omega\Omega\Omega\Omega}\), além de revalidar as derivadas já existentes, com integração das sensibilidades matriciais de ordem adequada.

## Limites

O ajuste depende da janela assintótica, da precisão das raízes e da forma de truncagem. A estabilidade entre tolerâncias é necessária, mas não substitui uma derivação analítica independente nem fornece raio rigoroso de convergência ou completude global.
