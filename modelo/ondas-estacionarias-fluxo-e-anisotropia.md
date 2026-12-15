# Ondas estacionárias: fluxo médio e anisotropia residual

**Estado:** cálculo analítico em aproximação local/WKB, com três campos canônicos independentes. Não é uma solução completa das equações de Einstein.

## 1. Correção conceitual: ondas viajantes

Para
\[
\chi=A\cos(kx-\omega t),
\]
o tensor canônico contém
\[
T_{0x}=\dot\chi\,\partial_x\chi
=-A^2\omega k\sin^2(kx-\omega t).
\]
Logo,
\[
\langle T_{0x}\rangle=-\frac12A^2\omega k\ne0.
\]
A média de fase não elimina o fluxo de uma onda viajante. Uma distribuição sem fluxo médio precisa balancear sentidos opostos de propagação.

## 2. Ansatz estacionário

Adotamos três campos:
\[
\chi_x=A\cos(kx)\cos(\omega t),\quad
\chi_y=A\cos(ky)\cos(\omega t),\quad
\chi_z=A\cos(kz)\cos(\omega t),
\]
com \(\omega^2=k_{\rm phys}^2+m^2\) em uma região local onde a expansão é lenta. Em FLRW, o número de onda físico é \(k_{\rm phys}=k/a\), e a forma temporal exata deve ser substituída pela solução WKB apropriada quando \(a(t)\) varia.

Para o campo na direção \(x\):
\[
\dot\chi_x=-A\omega\cos(kx)\sin(\omega t),\quad
\partial_x\chi_x=-Ak\sin(kx)\cos(\omega t).
\]
Portanto,
\[
T_{0x}=A^2\omega k\sin(kx)\cos(kx)\sin(\omega t)\cos(\omega t).
\]
A média sobre períodos e comprimentos de onda é zero. O mesmo vale para as outras duas componentes. O fluxo local, contudo, não é identicamente zero.

## 3. Energia média

A densidade de energia de cada campo é
\[
\rho_x=\frac12\left[\dot\chi_x^2+
\frac{(\partial_x\chi_x)^2}{a^2}+m^2\chi_x^2\right].
\]
Médias independentes sobre posição e tempo dão
\[
\langle\dot\chi_x^2\rangle=\frac14A^2\omega^2,
\quad
\left\langle\frac{(\partial_x\chi_x)^2}{a^2}\right\rangle
=\frac14A^2k_{\rm phys}^2,
\quad
\langle m^2\chi_x^2\rangle=\frac14m^2A^2.
\]
Com a relação de dispersão local:
\[
\langle\rho_x\rangle=\frac14A^2\omega^2.
\]
Para os três campos:
\[
\boxed{\langle\rho_{\rm tot}\rangle=\frac34A^2\omega^2.}
\]

## 4. Anisotropia residual RMS

A parte anisotrópica do tensor espacial é determinada pelos gradientes:
\[
\Pi^i{}_j=q_i\delta^i_j-\frac13\delta^i_j(q_x+q_y+q_z),
\]
onde
\[
q_x=A^2k_{\rm phys}^2\sin^2(kx)\cos^2(\omega t),
\]
e analogamente para \(q_y,q_z\).

Para médias independentes uniformes em posição e tempo:
\[
\langle q_i\rangle=\frac14Q,\quad
\langle q_i^2\rangle=\frac{9}{64}Q^2,\quad
\operatorname{Var}(q_i)=\frac{5}{64}Q^2,
\quad Q=A^2k_{\rm phys}^2.
\]
Como os três campos dependem de coordenadas espaciais independentes,
\[
\left\langle\Pi^i{}_j\Pi^j{}_i\right\rangle
=\frac{5}{32}Q^2.
\]
Assim, definindo o RMS pela raiz da média dessa norma:
\[
\boxed{\Pi_{\rm RMS}=\sqrt{\frac{5}{32}}A^2k_{\rm phys}^2.}
\]
A razão com a energia média é
\[
\boxed{
\frac{\Pi_{\rm RMS}}{\langle\rho_{\rm tot}\rangle}
=\frac{\sqrt{5}}{3\sqrt2}
\frac{k_{\rm phys}^2}{\omega^2}
}.
\]
O coeficiente numérico é aproximadamente 0,527. No limite relativístico \(k_{\rm phys}\gg m\), essa razão não é pequena: a isotropia média não implica pequenas tensões anisotrópicas locais. No limite \(k_{\rm phys}\ll m\), o gradiente é suprimido em relação à energia de massa.

**Importante:** este RMS é específico do ansatz de três ondas estacionárias, de amplitudes iguais, com médias independentes sobre posição e tempo. Não é um limite universal para campos escalares.

## 5. O que o cálculo não demonstra

- Não resolve as equações de Einstein para a métrica perturbada.
- Não inclui a resposta gravitacional sobre as fases e amplitudes.
- Não demonstra estabilidade do padrão estacionário.
- Não estabelece uma média covariante única nem elimina backreaction.
- Não prova que a configuração possa existir globalmente em um universo em expansão.

O resultado é um diagnóstico quantitativo da fonte em uma aproximação local, não uma solução cosmológica.
