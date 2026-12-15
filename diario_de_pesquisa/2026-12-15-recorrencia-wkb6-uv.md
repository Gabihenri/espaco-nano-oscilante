# Recorrência WKB de sexta ordem e teste UV

**Data:** 15/12/2026

## Motivação

A comparação WKB2/WKB4 mostrou uma cauda de Bogoliubov compatível com \(k^{-4}\) e energia de excitação relativa finita. O passo seguinte é elevar a ordem da preparação e testar se a diferença WKB4/WKB6 decai mais rapidamente.

## Método

A recorrência foi construída simbolicamente por contagem formal de derivadas com parâmetro \(\lambda\), incluindo \(W^{(6)}\). O verificador testa o cancelamento dos coeficientes de Riccati até ordem adiabática seis, positividade da frequência, Wronskianos e identidade de Bogoliubov. A comparação UV usa \(a(\eta)=\eta^2\), \(m=1\), \(\eta_0=1\), \(8\leq k\leq2048\).

## Cautela

A integral de energia de excitação finita não prova Hadamard. O ajuste de potência numa janela finita não substitui uma demonstração assintótica. Resultados serão acrescentados após CI.
