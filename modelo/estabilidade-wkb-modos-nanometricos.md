# Estabilidade WKB e evolução dos modos nanométricos

**Estado:** análise linear do campo livre sobre FLRW prescrito. Não inclui ainda a resposta gravitacional completa.

## 1. Equação modal

Para um campo canônico livre com potencial \(V=m^2\chi^2/2\), expandido em modos comóveis,
\[
\chi(t,\mathbf x)=\int d^3k\,\chi_{\mathbf k}(t)e^{i\mathbf k\cdot\mathbf x},
\]
cada modo satisfaz
\[
\ddot\chi_{\mathbf k}+3H\dot\chi_{\mathbf k}
+\omega_k^2(t)\chi_{\mathbf k}=0,
\qquad
\omega_k^2(t)=\frac{k^2}{a^2}+m^2.
\]

Em um fundo FLRW fixo, com \(a(t)>0\), trata-se de um oscilador amortecido por expansão, não de um oscilador com frequência constante.

## 2. Aproximação WKB

Defina \(u_k=a^{3/2}\chi_k\). Então
\[
\ddot u_k+\left[
\omega_k^2-\frac32\dot H-\frac94H^2
\right]u_k=0.
\]
Quando a frequência varia lentamente,
\[
\left|\frac{\dot\omega_k}{\omega_k^2}\right|\ll1,
\qquad
\frac{H}{\omega_k}\ll1,
\]
a solução WKB dominante é
\[
\boxed{
\chi_k(t)\simeq
\frac{C_k}{a^{3/2}\sqrt{\omega_k}}
\cos\left(\int^t\omega_k(t')dt'+\varphi_k\right).
}
\]

A amplitude não permanece constante. Ela decai como \(a^{-3/2}\omega_k^{-1/2}\).

## 3. Limites relativístico e não relativístico

Para número de onda comóvel fixo:

- Se \(k/a\gg m\), então \(\omega_k\simeq k/a\), amplitude \(\chi_k\propto a^{-1}\), e a densidade média do modo escala como \(a^{-4}\).
- Se \(k/a\ll m\), então \(\omega_k\simeq m\), amplitude \(\chi_k\propto a^{-3/2}\), e a densidade média escala como \(a^{-3}\).

Esses são os comportamentos usuais de radiação e matéria não relativística, respectivamente. Não são um mecanismo de energia escura.

## 4. Escala de 1 nm

Se o comprimento de onda físico atual é \(\lambda=1\,\mathrm{nm}\), então
\[
k_{\rm phys}=2\pi/\lambda\simeq6.28\times10^9\,\mathrm{m}^{-1}.
\]
Para comprimento de Compton reduzido também igual a 1 nm, \(m c/\hbar=10^9\,\mathrm{m}^{-1}\). A frequência angular local é
\[
\omega\simeq c\sqrt{k_{\rm phys}^2+(mc/\hbar)^2}
\simeq1.91\times10^{18}\,\mathrm{s}^{-1}.
\]
Com \(H_0\simeq2.2\times10^{-18}\,\mathrm{s}^{-1}\),
\[
H_0/\omega\simeq1.2\times10^{-36}.
\]
A expansão é extremamente lenta comparada a um ciclo local hoje. Isso justifica WKB localmente, mas não garante estabilidade gravitacional nem que a escala física permaneça 1 nm ao longo da história: para modo comóvel fixo, \(\lambda_{\rm phys}\propto a\).

## 5. O que significa estabilidade neste cálculo

Para campo livre no fundo fixo, cada modo linear é um oscilador com frequência positiva \(\omega_k^2>0\). Não há crescimento exponencial intrínseco no problema de teste. A expansão dilui a amplitude.

Mas isso não responde à estabilidade do sistema acoplado:
- a métrica responde a \(T_{\mu\nu}\);
- as perturbações métricas acoplam-se aos modos do campo;
- perturbações de densidade podem crescer gravitacionalmente em certos intervalos de comprimento de onda;
- uma superposição estacionária pode não permanecer com o mesmo padrão quando a métrica dinâmica é incluída.

## 6. Conclusão

O padrão de três ondas estacionárias é estável como superposição linear de modos livres em um fundo FLRW prescrito, no sentido limitado de que não há instabilidade exponencial do oscilador de teste. A amplitude evolui com a expansão. A estabilidade Einstein–Klein-Gordon permanece em aberto.
