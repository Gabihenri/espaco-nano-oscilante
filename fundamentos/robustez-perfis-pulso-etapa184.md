# Etapa 184 — Robustez do espalhamento sob deformações do pulso

**Data:** 15/12/2026  
**Projeto:** Espaço Nano-Oscilante  
**Escopo:** espalhamento temporal de um modo escalar de teste; ainda não é dinâmica derivada para o setor nano-oscilante.

## 1. Questão

A forma gaussiana de beta encontrada na Etapa 182 é consequência geral de um pulso suave ou depende especificamente do perfil ímpar-gaussiano? Comparamos três potenciais suaves, ímpares e localizados, mantendo a mesma normalização de baixa frequência.

## 2. Família de pulsos

Definimos U_f(x)=b f(x)/I_f, com I_f=integral de 0 a infinito de x f(x) dx, x=k_c eta, q=k/k_c, b>=0:

- Gaussiano: f_G=x exp[-x²/(2s²)];
- Sech: f_S=x sech(x/s);
- Lorentziano regularizado: f_L=x[1+(x/s)²]^-3;

com s=1/sqrt(2). As normalizações são I_G=sqrt(2 pi)s³, I_S=pi³s³/4 e I_L=pi s³/8. Todos satisfazem integral x U_f dx=b e beta^(1)(0)=b. Isso iguala o limite infravermelho, não os espectros em q>0.

## 3. Método

Integramos v''+[q²+U_f(x)]v=0 com modo positivo inicial exp(-iqx)/sqrt(2q), extraindo alpha e beta no extremo final pela decomposição assintótica da Etapa 183. Born é calculado por beta^(1)=1/q integral_0^infinito U_f(x) sin(2qx) dx. Usamos DOP853, rtol=2e-11, atol=2e-13, e q=(0.25,0.5,1,1.5,2). Extensões: 8 para gaussiano, 15 para sech e 100 para lorentziano; a cauda lorentziana também foi comparada em 80 e 120.

## 4. Resultados

Maior erro relativo complexo e maior erro relativo de módulo na banda:

| Perfil | b | Erro complexo máximo | Erro de módulo máximo |
|---|---:|---:|---:|
| Gaussiano | 0,01 | 0,823% | 0,00321% |
| Gaussiano | 0,05 | 4,113% | 0,08023% |
| Gaussiano | 0,10 | 8,205% | 0,31974% |
| Sech | 0,01 | 0,501% | 0,00093% |
| Sech | 0,05 | 2,504% | 0,02318% |
| Sech | 0,10 | 5,004% | 0,09263% |
| Lorentziano | 0,01 | 1,169% | 0,00635% |
| Lorentziano | 0,05 | 5,838% | 0,15835% |
| Lorentziano | 0,10 | 11,620% | 0,62885% |

A forma temporal altera fase e espectro de Born. A diferença entre coeficientes complexos é dominada pela fase; a diferença entre módulos é muito menor. O perfil sech teve menor erro complexo entre estes três perfis, e o lorentziano o maior. Isso não é uma classificação universal.

## 5. Controles e limites

- Identidade canônica |alpha|²-|beta|²=1 testada para os três perfis.
- Erro absoluto omitido compatível com ordem b² no regime fraco; erro relativo compatível com ordem b.
- A cauda lorentziana exige intervalo maior; sua convergência foi testada.
- Erros relativos em beta não são estáveis quando beta fica muito pequeno; não extrapolamos para toda a região UV.

## 6. Classificação epistêmica

**Demonstrado numericamente neste ensaio:** a resposta de espalhamento depende da forma temporal do pulso, mesmo com a mesma normalização infravermelha. A gaussiana de Born não é universal para esta família.

**Aproximação:** os valores dependem da faixa de q, amplitude, convenção in/out e precisão numérica.

**Em aberto:** qual perfil, se algum, seria selecionado por uma ação física do Espaço Nano-Oscilante; existência dessa ação; identificação do campo; escala física de referência; compatibilidade covariante com FLRW.

## 7. Decisão

Manter a gaussiana como ansatz de teste, não como previsão física. Não iniciar backreaction nem converter k_c para nanômetros. Próxima etapa: investigar critérios físicos para selecionar o potencial temporal a partir de uma ação.

## 8. Reprodutibilidade

Código: verificadores/robustez-perfis-pulso-etapa184.py.  
Workflow: .github/workflows/robustez-perfis-pulso-etapa184.yml.
