# Planejamento de frequências — Senoide SND-01

Etapa 0 da [sequência de projeto](sequencia-de-projeto.md). Status: **proposto. F1, F2 e F7 aplicados; F3–F6 viram requisitos das etapas 2, 5 e 6 (seção 8).**

Este documento escolhe a frequência de chaveamento dos pré-reguladores, a origem do relógio de sincronismo e as fases. Também confere onde caem as frequências internas da bancada em relação aos sinais do aluno e à cadeia do gerador. Resolve a pendência R8 do [orçamento de ruído](orcamento-de-ruido.md).

> **Valores estimados.** Os dados do TPS54360 vêm do datasheet (SLVSBB4G). Capacitâncias de pino, perdas e limiares de Eco-mode são estimativas, marcadas com **(c)**.

---

## 1. Mapa de frequências

| Faixa | Origem | Tipo | Onde atua |
|---|---|---|---|
| 0,1 Hz – 1 MHz | Gerador (OUT, OUT-PWR) | Sinal | Matriz, BNCs |
| 10 Hz – 160 kHz | Experimentos do catálogo (o mais alto é a ressonância RLC com 1 mH e 1 nF: 159 kHz) | Sinal | Matriz |
| 40 – 400 Hz | OUT-ISO (T1) | Sinal | Bloco A, matriz |
| 60 Hz | Corrente de modo comum do adaptador, laços de terra | Interferência | Terra, ponta |
| 120 Hz | Ondulação do adaptador | Interferência | Entrada de 24 V |
| 1 kHz e harmônicas | Calibrador | Sinal interno | TP do calibrador |
| ≈ 100 Hz e ≈ 6–7 kHz (c) | Quadro e varredura de linhas do OLED | Interferência | +3,3 V digital |
| 6–21 kHz | Ressonância dos filtros π (amortecida) | — | Entrada dos LDOs |
| ≤ 20–40 kHz | Cruzamento das malhas dos conversores (seção 5) | — | Pré-reguladores |
| 50 – 130 kHz (c) | Comutação do adaptador | Interferência | Entrada de 24 V |
| 400 kHz e harmônicas | Pré-reguladores (seção 3) | Interferência | Zona chaveada |
| 400 kHz | I²C do OLED (modo rápido), em rajadas | Digital | Zona digital |
| ≈ 2 MHz | Corte do filtro de reconstrução | — | Gerador |
| 4 MHz e harmônicas | Oscilador de sincronismo X2 (seção 4) | Digital | Zona chaveada |
| 12 MHz | Cristal do RP2040 | Digital | Zona digital |
| 24–26 MHz | MCLK do AD9833 e imagens em 25 MHz ± f | Digital | Gerador |
| 48 / 125 MHz | USB / sistema do RP2040 | Digital | Zona digital (acima da BW de 20 MHz) |
| 10 – 300 MHz | Bordas de comutação | Picos | Zona chaveada |

---

## 2. Requisitos

1. A frequência de chaveamento e as harmônicas mais fortes ficam acima da banda dos experimentos, com folga de pelo menos 2,5×: f_sw ≥ 400 kHz.
2. Todos os pré-reguladores operam na mesma frequência, sem batimentos entre eles (CLAUDE.md §4.2).
3. O sincronismo não depende do firmware: a bancada precisa funcionar igual durante a atualização por USB (BOOTSEL) e se o firmware travar.
4. Os conversores respeitam o tempo mínimo ligado do TPS54360 em toda a faixa de entrada.
5. A cadeia do gerador não pode depender do filtro de reconstrução para rejeitar o chaveamento, porque 400 kHz e as harmônicas até 2 MHz passam pelo filtro.

---

## 3. Frequência de chaveamento (F1)

### 3.1 Limite superior: tempo mínimo ligado

O tempo mínimo controlável do TPS54360 é de 135 ns (típico; o datasheet não dá máximo). Com 30 % de margem, o projeto exige t_on ≥ 175 ns. No buck não síncrono, D = (Vout + Vd) / (Vin + Vd); no inversor, D = (|Vout| + Vd) / (Vin + |Vout| + Vd), com Vd ≈ 0,5 V. O pior caso é Vin = 26,4 V.

| Conversor | D mínimo | t_on em 400 kHz | f_sw máxima (t_on ≥ 175 ns) |
|---|---:|---:|---:|
| U2 +15,5 V | 0,595 | 1,49 µs | 3,4 MHz |
| U3 −15,5 V | 0,377 | 943 ns | 2,2 MHz |
| U4 +6 V | 0,242 | 604 ns | 1,4 MHz |
| U5 rastreador (V_aj = 0, saída 3,5 V) | 0,149 | 372 ns | **850 kHz** |

O rastreador U5 limita a frequência comum a ≈ 850 kHz. No surto de 38,9 V, U5 ainda fica com 254 ns em 400 kHz.

### 3.2 Por que não mais alto

- **Eco-mode.** A corrente em que o conversor entra em Eco-mode cresce com L · f (seção 7 do orçamento de ruído). Em 800 kHz, o L precisaria cair para ≈ 16 µH para manter a margem de U2 e U3 em vazio. Isso devolveria a ondulação de corrente ao valor de 400 kHz.
- **Perdas de comutação.** Dobram; são ≈ 0,06 W por conversor em 400 kHz (c).
- **Folga do U5.** Ficaria em 6 % em 800 kHz, contra 2,1× em 400 kHz.

### 3.3 Decisão

**f_sw = 400 kHz**, como já estava na especificação. RT = 101756 / f_sw(kHz)^1,008 = 242,5 kΩ, então **RT = 243 kΩ (1 %)**. Sem relógio, cada conversor oscila livre em ≈ 400 kHz.

---

## 4. Sincronismo e fases (F2)

### 4.1 Opções

| Opção | A favor | Contra |
|---|---|---|
| PWM ou PIO do RP2040 | Nenhuma peça extra; fases exatas | Depende do firmware. Em BOOTSEL, no reset e na atualização, os conversores voltam a oscilar livres, com batimentos na faixa de áudio |
| Oscilador RC (74HC14) + flip-flops (74HC74) | Independente do firmware | Saídas com duty de 50 %, ruins para o acoplamento capacitivo (seção 4.3). A tolerância de ±15–20 % do RC (c) leva a ondulação do inversor acima de 20 mVpp em 320 kHz |
| **Oscilador de 4 MHz (X2) + contador 74HC4017 (U25)** | Independente do firmware; ±50 ppm; pulsos de 10 % em 10 fases de 36°; peças muito comuns | Duas peças (≈ R$ 6,50) |

### 4.2 Decisão

X2 (4,000 MHz, 3,3 V) → U25 (74HC4017) → 400 kHz em 10 saídas, cada uma alta durante 10 % do período.

| Saída | Fase | Conversor |
|---|---:|---|
| Q0 | 0° | U2 (+15,5 V) |
| Q5 | 180° | U3 (−15,5 V) |
| Q2 | 72° | U4 (+6 V) |
| Q7 | 252° | U5 (rastreador) |

- U2 e U3, os dois maiores, ficam em oposição de fase. U4 e U5 ficam entre eles.
- Use o **74HC4017**, não o CD4017: a série 4000 é lenta demais em 3,3 V.
- Alimentação: +3,3 V do U10 por RC (22 Ω + 1 µF). X2 e U25 ficam **dentro da zona chaveada**, para o relógio não atravessar a placa.

Ondulação de corrente na entrada de 24 V, a plena carga com 24 V, calculada com pulsos retangulares:

| Esquema | Corrente de ondulação (rms) | Pico da soma |
|---|---:|---:|
| Todos em fase | 1,02 A | 2,58 A |
| Só U2/U3 em oposição | 0,52 A | 1,83 A |
| **Fases do 74HC4017** | **0,45 A** | **1,63 A** |

A ondulação de corrente cai 56 %. Isso alivia os capacitores de entrada, o laço do cabo do adaptador e o choque L9.

### 4.3 Injeção no pino RT/CLK

Dados do datasheet:

- Limiar alto: até 2,0 V. Limiar baixo: 0,5 V ou mais. Pulso mínimo de 15 ns.
- Máximos absolutos do pino: −0,3 V a **3,6 V**. Um relógio de 5 V ligado direto queimaria o pino.
- O datasheet recomenda acoplar o relógio por um capacitor de 10 pF, com RT ligado do pino ao GND.

Com acoplamento capacitivo, a média da tensão no pino vai a zero, e por isso o duty importa. A amplitude no pino é A ≈ 3,3 V · 10 pF / (10 pF + C_pino) ≈ 2,5 V, com C_pino ≈ 3 pF (c) e τ = RT · 13 pF ≈ 3,2 µs. Em regime:

| Duty | Máximo no pino | Mínimo no pino | Situação |
|---|---:|---:|---|
| 50 % (flip-flop) | ≈ 1,5 V | ≈ −1,5 V | Não cruza 2,0 V e passa de −0,3 V |
| 25 % | ≈ 2,1 V | ≈ −0,8 V | Cruza 2,0 V sem margem e passa de −0,3 V |
| **10 % (74HC4017)** | **≈ 2,4 V** | **≈ −0,35 V** | Cruza os limiares; o mínimo fica no limite do máximo absoluto |

Decisão:

- Pulsos de 10 % acoplados por 10 pF C0G (50 V, porque no U3 o capacitor vê os 15,5 V do GND do CI).
- Prever footprint de um Schottky (BAT54) do pino ao GND de cada CI, para grampear o mínimo em ≈ −0,2 V. Ele é montado só se a medição da etapa 2 mostrar o pino abaixo de −0,3 V. A fuga do BAT54 só afeta a frequência livre, sem relógio.
- **Partida e falha.** Sem alimentação, o 74HC4017 não carrega o pino, porque o capacitor bloqueia DC. Os conversores partem livres pelo RT, U4 inclusive (ele alimenta o próprio relógio), e travam no relógio em até 78 µs depois que o +3,3 V sobe. Se o relógio parar, o datasheet diz que a frequência cai a 150 kHz e volta ao valor do RT. É um transitório sem dano, mas nessa condição o orçamento de ruído não vale.

---

## 5. Malhas de controle (F3)

| Item | Valor | Requisito para a etapa 2 |
|---|---|---|
| Cruzamento dos bucks (U2, U4, U5) | ≤ f_sw / 10 = 40 kHz | Compensação pelo procedimento do datasheet |
| Zero no semiplano direito do inversor U3 | f_RHPZ = (1 − D)² · R_carga / (2π · L · D) ≈ 99 kHz (Vin = 21,6 V, D = 0,418, 25,4 Ω, 33 µH) | Cruzamento ≤ 20 kHz (≤ f_RHPZ / 5) |
| Ressonância dos filtros π | 6–21 kHz, pico ≤ 4 dB | Realimentação tirada **antes** do filtro π (em C1), para a ressonância ficar fora da malha |
| Rastreador U5 × LM317 | — | Malha do U5 mais lenta que a do LM317 (já na etapa 2) |
| Partida | O TPS54360 divide f_sw por 8, 4 e 2 durante o soft-start (50–200 kHz) | Transitório de milissegundos; sem efeito no orçamento de ruído |

---

## 6. Gerador e harmônicas

### 6.1 Chaveamento dentro da faixa do gerador

400 kHz, 800 kHz, 1,2 MHz, … caem dentro da varredura do gerador (até 1 MHz) e abaixo do corte do filtro de reconstrução (≈ 2 MHz). O filtro não protege contra elas, o que confirma a decisão do orçamento de ruído: a defesa é o filtro π nos ±15,5 V, o PSRR e o layout. A estimativa na OUT é ≈ 8 µVpp, invisível no osciloscópio. Num Bode perto de 400 kHz, nada aparece acima do piso.

### 6.2 Imagens do DDS

- **Imagens.** Com MCLK de 25 MHz, a primeira imagem cai em 25 MHz − f, entre 24 e 25 MHz. O filtro elíptico de 7ª ordem com corte em ≈ 2 MHz dá > 60 dB ali (já está no checklist da etapa 6).
- **Queda sinc.** Em 1 MHz, ela é de −0,02 dB, desprezível.

### 6.3 Triangular × filtro de reconstrução (F4)

Uma triangular precisa das harmônicas ímpares até pelo menos a 9ª para manter a forma. Com corte em 2 MHz:

- até ≈ 200 kHz, a forma é boa;
- em 1 MHz, só a fundamental passa, e a saída vira senoide.

O elíptico ainda tem ondulação e atraso de grupo perto do corte. Propostas para a etapa 6:

- **(a)** desviar a triangular do filtro elíptico para um RC simples (≈ 5 MHz), suficiente para as imagens de 25 MHz;
- **(b)** ou especificar a triangular só até 200 kHz.

Qualquer das duas muda a §4.3 do `CLAUDE.md`.

### 6.4 Pulso com duty de 1 % (F5)

O pulso de 1 % em 1 MHz dura **10 ns**. Gerado por comparador sobre a **senoide**, o limiar fica perto do pico, onde a inclinação é mínima. Com 1 mV de ruído e 1 V de pico, o jitter é Δt = 1 mV / (2π · 1 MHz · 1 V · sen(π · 0,01)) ≈ 5 ns, metade do pulso. Sobre a **triangular**, a inclinação é constante (4 · A · f) e o jitter cai para ≈ 0,25 ns. A largura do pulso também passa a variar linearmente com o limiar do DAC.

Propostas para a etapa 6:

- **(a)** gerar quadrada e pulso com o comparador sobre a triangular não filtrada pelo elíptico (ver F4);
- **(b)** especificar duty de 1–99 % até 100 kHz e de 10–90 % até 1 MHz.

Com o substituto do comparador (TLV3201, 40 ns), o duty mínimo em 1 MHz fica ainda maior. (b) muda a §4.3 do `CLAUDE.md`.

### 6.5 Bordas da quadrada na OUT (F6)

A quadrada sai do comparador com bordas de nanossegundos, mas passa pelo OPA552, que tem slew rate de 24 V/µs. Os tempos de subida (10–90 %) na OUT ficam em:

| Amplitude | Tempo de subida |
|---|---:|
| 5 Vpp | ≈ 170 ns |
| 20 Vpp | ≈ 670 ns |

Isso é da mesma ordem dos tempos de chaveamento de um BC547. No **experimento 09** (transistor como chave), o aluno mediria a borda do gerador, e não a do transistor. Proposta: o PA-09 e o GL-09 usam o **SYNC** (TTL de 3,3 V, < 20 ns) com um resistor de base para acionar o transistor. O manual do gerador deve informar o tempo de subida da OUT em função da amplitude.

---

## 7. Fontes digitais (F7)

| Fonte | Risco | Regra |
|---|---|---|
| SPI do AD9833, AD5443 e MCP4822 | Rajadas de bordas a cada passo da varredura, na faixa de áudio | SCLK ≤ 5 MHz, com resistores de 33 Ω em série junto ao RP2040. Trilhas sobre o plano, longe do filtro de reconstrução e do OPA552. Na varredura, escrever no registrador de frequência inativo do AD9833 e trocar com um único comando (FSELECT) |
| I²C do OLED (400 kHz) | Rajadas de ≈ 23 ms a cada quadro completo | O firmware só atualiza o display quando o conteúdo muda. O cabo do OLED fica longe da matriz |
| Varredura do OLED (≈ 6–7 kHz (c)) | Pulsos de corrente no +3,3 V | U10 alimentado por ferrite própria, fora do π do +5 V (orçamento de ruído, §5.2) |
| Calibrador de 1 kHz | Bordas rápidas perto dos BNCs | Tempo de subida de ≈ 100 ns por RC (suficiente para compensar a ponta); o firmware liga o calibrador pelo menu |
| Cristal de 12 MHz | Dentro da BW de 20 MHz | Laço do cristal mínimo, na zona digital |
| X2 + U25 (4 MHz) | Harmônicas de 4 MHz | Dentro da zona chaveada, alimentados por RC |

---

## 8. Pendências e decisões

| # | Item | Decisão / proposta | Situação | Afeta |
|---|---|---|---|---|
| F1 | Frequência de chaveamento | 400 kHz; RT = 243 kΩ | **Aplicado** | §4.2, etapa 2 |
| F2 | Relógio de sincronismo (resolve R8) | X2 (4 MHz) + U25 (74HC4017); fases 0°/180°/72°/252°; pulsos de 10 % por 10 pF; footprint de BAT54 | **Aplicado** (BOM, CLAUDE.md) | Etapa 2 |
| F3 | Malhas de controle | Cruzamento ≤ 40 kHz nos bucks e ≤ 20 kHz no inversor; realimentação antes do filtro π | Requisito | Etapa 2 |
| F4 | Triangular × filtro elíptico | Desvio para RC simples ou triangular até 200 kHz | Pendente: muda §4.3 | §4.3, etapa 6 |
| F5 | Pulso de 1 % | Comparador sobre a triangular; duty 1–99 % até 100 kHz e 10–90 % até 1 MHz | Pendente: muda §4.3 | §4.3, etapa 6 |
| F6 | Bordas da quadrada na OUT | Informar o tempo de subida no manual; o exp. 09 usa o SYNC | Pendente | Etapa 6, PA/GL-09 |
| F7 | Fontes digitais | Regras da seção 7 | **Aplicado** (sequência de projeto) | Etapas 5, 6, 11, firmware |

---

## 9. Conclusão

- **400 kHz fica.** É a menor frequência com 2,5× de folga sobre a banda dos experimentos, e o U5 aceita até ≈ 850 kHz.
- **O relógio é próprio**, independente do firmware: X2 + 74HC4017, com U2 e U3 em oposição de fase. A ondulação de corrente na entrada cai 56 %.
- **O filtro de reconstrução não protege contra o chaveamento**, mas impõe limites ao próprio gerador. Saíram três propostas para a §4.3 do `CLAUDE.md`: F4 (triangular), F5 (pulso) e, do orçamento de ruído, R6 (atenuador). Elas esperam aprovação.
