# Orçamento de potência — Senoide SND-01

Etapa 0 da [sequência de projeto](sequencia-de-projeto.md). Status: **revisado; P1, P2, P3, P8 e P10 aprovados e aplicados à especificação.** Os componentes seguem a [revisão de disponibilidade](selecao-de-componentes.md).

Este documento calcula, para o pior caso, a corrente e a potência de cada trilho, de cada pré-regulador e da entrada de 24 V. Também calcula a dissipação de cada regulador, em operação normal e em curto. A especificação normativa está no [`CLAUDE.md`](../CLAUDE.md). Divergências entre a especificação e o resultado dos cálculos estão na [seção 8](#8-pendências-e-propostas-de-mudança) e só viram especificação depois de aprovadas.

> **Valores estimados.** As correntes quiescentes, as eficiências e as resistências térmicas (θJA) abaixo são estimativas de projeto, tiradas de valores típicos de datasheet e de experiência. Cada uma deve ser confirmada no datasheet (ou no WEBENCH, no caso das eficiências) na etapa em que o componente for projetado. As linhas marcadas com **(c)** precisam de confirmação.

---

## 1. Premissas

| Premissa | Valor |
|---|---|
| Entrada | 24 V nominal; 21,6 V mínimo (−10 %); 26,4 V máximo (+10 %) |
| Adaptador | Mean Well GST36B24: 36 W, 1,5 A |
| Ambiente | 35 °C (ensaio térmico da seção 8 do CLAUDE.md) |
| Ar interno junto à placa | 50 °C (ambiente + 15 °C de autoaquecimento, estimado) |
| Pior caso | Todos os trilhos do aluno no limite de corrente + gerador entregando 200 mA DC |
| Gerador em DC | Em DC, toda a corrente sai de **um** trilho (±15,5 V). Cada pré-regulador é dimensionado para ter o gerador inteiro sobre ele; para a soma da entrada, o gerador fica sobre o trilho de menor eficiência (−15,5 V) |
| Fonte ajustável | Folga do rastreador de 3,5 V (proposta P5; a especificação atual diz 2,5 V) |

---

## 2. Cargas por trilho

### 2.1 +3,3 V (U10, alimentado pelo +6 V)

| Carga | Ref. | Corrente (mA) | Observação |
|---|---|---:|---|
| MCU | U13 RP2040 | 50 | 2 núcleos a 133 MHz + USB, pior caso (c) |
| Flash QSPI | U14 W25Q16 | 25 | Leitura contínua, máx. (c) |
| Display OLED 1,3" | DISP1 | 30 | Todos os pixels acesos (c) |
| Oscilador 25 MHz | X1 | 5 | (c) |
| DDS | U16 AD9833 | 5 | (c) |
| DAC de offset | U18 MCP4822 | 1 | Ganho 1× (ver P9) |
| Comparador SYNC | U22 TLV3501 | 5 | (c) |
| Calibrador | U23 + divisor | 3 | Divisor de 0,1 % de ~1 kΩ |
| Shunt V_aj | U12 INA180 | 0,5 | |
| LEDs de status | LED2–LED5 | 8 | 4 × 2 mA (via Q3–Q6) |
| Encoder, teclas, pull-ups | — | 1 | |
| **Subtotal** | | **133,5** | |
| **Projeto (+10 %)** | | **150** | |

### 2.2 +5 V do aluno (U8 → U9 limitador)

| Carga | Corrente (mA) | Observação |
|---|---:|---|
| Circuito do aluno | 500 | Especificação |
| **Pior caso (limite do U9)** | **600** | U8 é dimensionado para o limite |

### 2.3 +12 V e −12 V (U6 LT3045 / U7 LT3094)

O LDO entrega o trilho do aluno **e** as cargas internas ligadas a ele. O ILIM limita a soma.

| Carga | +12 V (mA) | −12 V (mA) | Observação |
|---|---:|---:|---|
| U19, U20 OPA2192 (filtro, soma de offset) | 5 | 5 | 2 × 2,4 mA (c) |
| Bloco B (BJT emissor comum) | 3 | — | |
| Bloco C (amp-op) | 3 | 3 | TL072 |
| Bloco D (Wien) | 5 | 5 | TL072 + controle de ganho |
| Bloco E (regulador série) | 25 | — | Zener + carga do bloco |
| **Carga interna** | **41** | **13** | |
| Aluno (especificação) | 300 | 300 | |
| **Total necessário** | **341** | **313** | |
| ILIM especificado | 400 | 400 | Margem de 59 mA no +12 V (P3, aprovado; era 350 mA) |

Os pré-reguladores são dimensionados com o LDO no ILIM: **400 mA**.

### 2.4 V_aj (U5 → U11 LM317)

| Carga | Corrente (mA) | Observação |
|---|---:|---|
| Aluno | 200 | Limite da fonte ajustável |
| Carga mínima do LM317 (divisor de 240 Ω) | 5 | |
| **Total** | **205** | |

Tensão do rastreador no pior caso: 15 V + 3,5 V = **18,5 V**.

### 2.5 Gerador (U21 OPA552, alimentado pelos ±15,5 V filtrados)

| Carga | Por trilho (mA) | Observação |
|---|---:|---|
| Saída (DC, pior caso) | 200 | Sai de um só trilho |
| Quiescente OPA552 | 7 | Nos dois trilhos (c) |

---

## 3. Pré-reguladores

| Conversor | Saída | Carga (mA) | P_saída (W) | η estimada | P_entrada (W) | Perda (W) |
|---|---|---:|---:|---:|---:|---:|
| U2 buck | +15,5 V | 400 + 2,5 (Iq LT3045) + 7 + 200 = **610** | 9,46 | 92 % (c) | 10,28 | 0,82 |
| U3 inversor | −15,5 V | 400 + 2,5 (Iq LT3094) + 7 + 200 = **610** | 9,46 | 87 % (c) | 10,87 | 1,41 |
| U4 buck | +6 V | 600 + 150 = **750** | 4,50 | 88 % (c) | 5,11 | 0,61 |
| U5 rastreador | 18,5 V | **205** | 3,79 | 90 % (c) | 4,21 | 0,42 |

Os quatro conversores são TPS54360, que não é síncrono. As eficiências estimadas já cobrem a perda no diodo de roda livre (≈ 0,1–0,4 W por conversor (c)). Também cobrem os indutores dos filtros π e o choque de modo comum, que somam menos de 0,2 W.

Verificação do inversor U3, com Vin mínimo de 21,6 V:

- Corrente média no indutor: I_L = I_out · (Vin + |Vout|) / Vin = 0,61 · 37,1 / 21,6 ≈ **1,05 A**.
- Pico, com ripple de 40 %: ≈ **1,26 A**.
- Tensão na chave: Vin + |Vout| = 26,4 + 15,5 = **41,9 V** com Vin máximo (o TPS54360 opera até 60 V, com máximo absoluto de 65 V). O caso do surto está em P10.

---

## 4. Entrada de 24 V

Caso de pior soma: gerador sobre o −15,5 V.

| Bloco | P_entrada (W) |
|---|---:|
| U2 (+15,5 V; 410 mA, sem o gerador) | 6,91 |
| U3 (−15,5 V; 610 mA, com o gerador) | 10,87 |
| U4 (+6 V) | 5,11 |
| U5 (rastreador) | 4,21 |
| Proteção de entrada (PTC ≈ 0,2 Ω, Q1, U1, LED1) | 0,35 |
| **Total** | **27,5** |

| Condição | Corrente de entrada |
|---|---:|
| 24 V | **1,14 A** |
| 21,6 V (−10 %) | **1,27 A** |
| 21,6 V, OPA552 no limite interno (≈ 380 mA (c), ver P6) | **1,42 A** (30,7 W) |

O adaptador de 36 W fica com 76 % de carga no pior caso normal e 85 % com o gerador em curto. **OK.**

O PTC original (MF-R150) não servia (P1). O novo, RXEF250 (ou o substituto MF-RX250), tem Ihold de 2,5 A a 23 °C e ≈ 2 A a 50 °C (c): margem de ≈ 37 % sobre 1,42 A.

---

## 5. Dissipação nos reguladores lineares (operação normal)

| Ref. | Componente | Queda (V) | Corrente (A) | P (W) | θJA estimado (°C/W) | TJ a 50 °C de ar interno | Situação |
|---|---|---:|---:|---:|---:|---:|---|
| U6 | LT3045 (DFN-10) | 3,5 | 0,40 | 1,40 | 34 (c) | 98 °C | OK com cobre térmico |
| U7 | LT3094 (DFN-10) | 3,5 | 0,40 | 1,40 | 34 (c) | 98 °C | OK com cobre térmico |
| U8 | LDL1117S50R (SOT-223) | 1,0 | 0,60 | 0,60 | 60 (c) | 86 °C | OK com cobre térmico |
| U10 | LDL1117S33R (SOT-223) | 2,7 | 0,15 | 0,41 | 60 (c) | 75 °C | OK (P2; o AP2112K em SOT-23-5 dava 152 °C) |
| U11 | LM317 (TO-220 + HS1) | 2,8 | 0,205 | 0,57 | 30 com HS1 (c) | 67 °C | OK |
| U21 | OPA552 (DDPAK-7) | 15,5 | 0,20 + Iq | 3,32 | precisa ≤ 23 | — | **Crítico** (ver P6) |

A queda no LM317 (2,8 V) é a folga do rastreador (3,5 V) menos a queda no shunt (0,1 V) e no sensor do limitador (0,6 V).

OPA552: P = 15,5 V × 0,2 A + 31 V × 7 mA ≈ 3,3 W. Para TJ ≤ 125 °C com ar a 50 °C, θJA ≤ (125 − 50) / 3,3 ≈ **23 °C/W**. Isso exige área de cobre grande, com vias para L4, ou um dissipador.

---

## 6. Dissipação em curto-circuito

A especificação pede curto de qualquer trilho ao GND **por tempo indeterminado**, sem dano e com recuperação automática.

| Falha | Onde dissipa | P (W) | Mecanismo de proteção | Situação |
|---|---|---:|---|---|
| +12 V → GND | U6 LT3045 | 15,5 × 0,40 = **6,2** | ILIM + desligamento térmico em ciclos | **Inadequado para curto indefinido** (ver P4) |
| −12 V → GND | U7 LT3094 | **6,2** | idem | **Inadequado** (ver P4) |
| +5 V → GND | U9 TPS2553 | 5 × 0,6 = **3,0** (até o desligamento) | Limite + desligamento térmico com religamento automático | OK; não usar a versão -1, que trava desligada |
| V_aj → GND | U11 LM317 | ≈ **0,6** | Limitação de 200 mA + rastreador | OK **só se** o rastreador seguir a saída do LM317 (ver P5) |
| OUT-PWR → GND | U21 OPA552 | 15,5 × ≈ 0,38 = **5,9** (c) | Limite interno + desligamento térmico | **Crítico** (ver P6) |
| OUT (50 Ω) → GND | Resistor de 50 Ω | até 13² / 50 = **3,4** | Nenhum | **Reprovado** se o resistor for comum (ver P7) |

Os curtos não aumentam a corrente de entrada além da seção 4, porque os LDOs limitam a corrente. A exceção é o OPA552, com limite interno acima de 200 mA; esse caso está incluído na última linha da tabela de entrada.

---

## 7. Balanço térmico interno

Pior caso normal: potência dissipada dentro da bancada.

| Origem | P (W) |
|---|---:|
| Perdas dos pré-reguladores (U2–U5) | 3,26 |
| LDOs ±12 V | 2,80 |
| U8 + U10 | 1,01 |
| LM317 | 0,57 |
| OPA552 | 3,32 |
| Cargas internas (3,3 V + cargas internas de ±12 V) | 1,10 |
| Proteção de entrada | 0,35 |
| **Total dentro da bancada** | **≈ 12,4** |

Cerca de 15 W vão para os circuitos do aluno. Distribuídos numa placa de 300 × 220 mm, os 12 W são moderados. Os pontos quentes são o OPA552, os dois LDOs de ±12 V e o inversor U3. O requisito de superfície acessível ≤ 45 °C define onde eles podem ficar no floorplan (ver P6).

---

## 8. Pendências e decisões

| # | Item | Problema | Decisão / proposta | Situação | Afeta |
|---|---|---|---|---|---|
| P1 | PTC de entrada F1 | O MF-R150 tinha Ihold de 1,5 A a 23 °C, ≈ 1,17 A a 50 °C (c), abaixo de 1,27–1,42 A: desarmaria em operação normal. O Vmax de 30 V também ficava abaixo do surto de ensaio de 36 V | PTC de 2,5 A e ≥ 60 V (≈ 2 A a 50 °C (c)): Bourns MF-RX250, depois trocado pelo Littelfuse **RXEF250**, mais fácil de comprar ([seleção de componentes](selecao-de-componentes.md)) | **Aprovado** | §4.1, BOM, etapa 1 |
| P2 | LDO +3,3 V U10 | 0,41 W em SOT-23-5 dá TJ ≈ 152 °C | **LDL1117S33R** em SOT-223 (TJ ≈ 75 °C), da mesma família do U8. O AP7361C foi descartado porque aceita no máximo 6 V de entrada | **Aprovado** | BOM, etapa 3 |
| P3 | ILIM de ±12 V | 341 mA necessários contra 350 mA de ILIM, sem contar a tolerância do ILIM | ILIM nominal de **400 mA**. O LDO passa a dissipar 1,4 W em operação normal e 6,2 W em curto | **Aprovado** | §4.2, etapa 3 |
| P4 | Curto nos ±12 V | 6,2 W no LDO, com o desligamento térmico ciclando indefinidamente | Hiccup em hardware: PGOOD baixo desliga os dois LDOs (EN comum, preservando o sequenciamento) por ≈ 1 s e religa. A dissipação média cai para < 0,5 W. Não depender do firmware | Pendente | Etapa 3 |
| P5 | Rastreador da V_aj | Folga de 2,5 V < dropout do LM317 a 200 mA (≈ 2 V (c)) + shunt (0,1 V) + sensor do limitador (0,6 V) | Folga de 3,5 V. O rastreador deve seguir a **saída** do LM317, não o setpoint. Lembrete: o LM317 só chega a 0 V com o ADJ referenciado abaixo do GND (−12 V) | Pendente | §4.2, etapa 4 |
| P6 | OPA552 | 3,3 W normal e ≈ 5,9 W em curto (c); θJA ≤ 23 °C/W | Dissipador ou cobre dedicado; limitação externa de corrente em ≈ 220 mA para fixar o curto; posicionar sob a tampa ou longe das superfícies tocáveis | Posição resolvida no [floorplan](floorplan-preliminar.md) (sob a tampa); dissipador e limitação pendentes | Etapa 6 |
| P7 | Resistor de 50 Ω da OUT | Até 3,4 W em curto (offset de 10 V + amplitude) | 2 × 100 Ω / 3 W em paralelo, ou limitar no firmware a amplitude + offset quando o jumper estiver em 50 Ω | Pendente | Etapa 6 |
| P8 | Amplitude + offset | Com ±15,5 V, o OPA552 excursiona ≈ ±13 V a 200 mA (c). 20 Vpp + 10 V de offset exigiriam ±20 V | O firmware limita a soma do módulo do offset com a tensão de pico a **12,5 V** | **Aprovado** | §4.3, §5.3, etapa 6 |
| P9 | MCP4822 em 3,3 V | Com ganho 2× (4,096 V de saída), precisa de VDD ≥ 4,1 V | Usar ganho 1× e escalar no circuito analógico | Pendente | Etapa 6 |
| P10 | TVS × inversor | A SMBJ28A tem Vc de 45,4 V no Ipp; a chave do U3 veria 45,4 + 15,5 = 60,9 V, acima dos 60 V | **SMBJ24A**: Vc 38,9 V, então a chave vê 54,4 V. O VBR mínimo de 26,7 V fica acima de 26,4 V, mas sem margem: medir a fuga na etapa 1 | **Aprovado** | §4.1, BOM, etapa 1 |

---

## 9. Conclusão

- O pior caso de entrada é **27,5 W / 1,27 A** a 21,6 V; com o gerador em curto, **30,7 W / 1,42 A**. Os dois cabem no adaptador de 36 W.
- Os pré-reguladores U2 e U3 trabalham com 610 mA, U4 com 750 mA e U5 com 205 mA, todos dentro dos 3,5 A do TPS54360.
- P1, P2, P3, P8 e P10 estão aprovados e aplicados ao `CLAUDE.md`, à BOM e à sequência de projeto. P4–P7 e P9 ficam para as etapas indicadas.
