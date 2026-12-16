# Sensibilidade implícita das fronteiras C1 pela função de traço (γ = 0,03)

**Data:** 16/12/2026  
**Estado:** **homologada numericamente** pela CI 49821729934 (job 153505649596), no commit testado `583d0e75d245efc56f40cfb7fc0a88dc7b2c02f2`.

## Motivação e definição

Após a validação cruzada das dez raízes antiperiódicas, comparamos as inclinações secantes das fronteiras com a derivada implícita da condição de traço. Define-se
[
F(\varepsilon,\Omega)=\operatorname{tr}M_q(T;\varepsilon,\Omega)+1+e^{-2\gamma T},
\qquad T=2\pi/\Omega.
]
Se (F=0) define localmente uma fronteira diferenciável e (F_\Omega\ne0), então
[
\frac{d\Omega}{d\varepsilon}=-\frac{F_\varepsilon}{F_\Omega}.
]
A diferenciabilidade e a não degenerescência não são presumidas; são condições locais a avaliar.

## Protocolo computacional

O verificador `verificadores/C1_sensibilidade_implicita_traco_gamma003.py` integra a monodromia amortecida por DOP853 e estima as derivadas parciais por diferenças centrais em três pares de passos:
- (h_\varepsilon=2\times10^{-8},10^{-8},5\times10^{-9});
- (h_\Omega=2\times10^{-7},10^{-7},5\times10^{-8}).

Foram avaliadas as dez raízes refinadas (duas fronteiras em cada uma das cinco amplitudes), com `rtol=5,75×10⁻¹⁴`, `atol=5,75×10⁻¹⁵` e até 5000 subdivisões por período. O verificador controla Liouville, magnitude de (F_\Omega), dispersão entre estimadores e comparação com secantes entre amplitudes vizinhas.

## Resultados homologados

- CI: **49821729934**, job **153505649596**, conclusão `success`.
- Dez raízes avaliadas; três estênceis de diferenças centrais por raiz.
- Dispersão relativa máxima entre os três estimadores da inclinação: **(2,092\times10^{-5})**, contra o limite de aceitação de 3%.
- Maior módulo de inclinação implícita observado: **(1,732470526\times10^2)**.
- Maior erro de Liouville impresso nos registros individuais: da ordem de **(5,44\times10^{-15})**.
- Os valores de (F_\Omega) permaneceram afastados de zero na amostra; seu menor módulo registrado foi aproximadamente (3,2638\times10^{-3}).
- Os sinais são consistentes: inclinação negativa na fronteira esquerda e positiva na direita.

Inclinações implícitas (valor central da escala intermediária, (h_\varepsilon=10^{-8}), (h_\Omega=10^{-7})):

| ε | (d\Omega_-/d\varepsilon) | (d\Omega_+/d\varepsilon) |
|---:|---:|---:|
| 0,7120757568125 | −173,2474837 | +173,0659558 |
| 0,7120757812250 | −125,9342983 | +125,7544728 |
| 0,7120758056375 | −103,8214457 | +103,6408950 |
| 0,7120758300500 | −90,35676619 | +90,17621437 |
| 0,7120758544625 | −81,06266670 | +80,88232358 |

Secantes entre amplitudes vizinhas reportadas pelo verificador:
- esquerda: −145,8481323; −113,8129354; −96,62177425; −85,45740400;
- direita: +145,6682197; +113,6330090; +96,44187256; +85,27749412.

A diferença entre derivadas pontuais e secantes é esperada porque estas últimas são médias em intervalos finitos de amplitude; os resultados mostram coerência de sinal e escala, não identidade entre derivada e secante.

## Interpretação

Na amostra de dez raízes, a condição de traço é localmente não degenerada em relação a (Omega) e as estimativas da derivada implícita são numericamente estáveis sob redução simultânea dos passos. O módulo das inclinações diminui ao longo das cinco amplitudes amostradas, em ambos os lados. Esse comportamento é uma descrição local dos pontos calculados; não deve ser extrapolado como lei funcional.

## Limitações

- Três escalas concordantes não constituem prova matemática de diferenciabilidade; sustentam estabilidade numérica local da aproximação.
- As secantes entre cinco amplitudes não são derivadas exatas e não certificam a forma global das curvas.
- A análise não estabelece completude global da fronteira, exclusão de outras componentes ou de tangências fora da janela.
- Não deriva uma lei física universal nem resolve a compatibilidade cosmológica do modelo.

## Próxima etapa

Investigar a variação da inclinação com a amplitude por um teste independente de curvatura local, usando diferenças de derivadas e/ou ajuste quadrático com controle explícito de condicionamento. Manter a conclusão estritamente local e confrontar o resultado com as secantes já homologadas.
