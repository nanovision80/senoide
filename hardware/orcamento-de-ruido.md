# Orçamento de ruído — Senoide SND-01

Etapa 0 da [sequência de projeto](sequencia-de-projeto.md). Status: **proposto. R1–R3, R5 e R7 aplicados; R8 resolvido no [planejamento de frequências](planejamento-de-frequencias.md); R4 e R6 pendentes (seção 11).**

Este documento distribui o ruído admissível de cada trilho entre as fontes de ruído e fixa limites para cada ponto da cadeia: conversor → filtro π → LDO → trilho. A especificação normativa está no [`CLAUDE.md`](../CLAUDE.md). As cargas e as correntes vêm do [orçamento de potência](orcamento-de-potencia.md), e os componentes estão em [`selecao-de-componentes.md`](selecao-de-componentes.md).

> **Valores estimados.** PSRR em alta frequência, capacitância efetiva sob polarização, ruído de componentes sem curva no datasheet e limiares de Eco-mode são estimativas. As linhas marcadas com **(c)** precisam de confirmação na etapa do componente ou em bancada.

---

## 1. Requisitos e convenções

| Trilho | Limite (BW 20 MHz) | Origem |
|---|---|---|
| +12 V, −12 V | < 1 mVpp | CLAUDE.md §4.2 |
| +5 V | < 5 mVpp | CLAUDE.md §4.2 |
| V_aj | < 2 mVpp | CLAUDE.md §4.2 |

**Por que 1 mVpp.** Os menores sinais do catálogo de experimentos ficam entre 10 e 20 mVpp. São eles a entrada do amplificador BJT (exp. 08), o sinal diferencial (exp. 17) e a banda de rejeição no Bode (exp. 13). Com 1 mVpp, o ruído da bancada fica em 5–10 % do menor sinal: aparece na tela, mas não se confunde com o fenômeno.

**Convenções.**

- Ruído aleatório (gaussiano): Vpp ≈ 6,6 × Vrms, excedido em 0,1 % do tempo.
- Componentes determinísticas (ondulação, picos, rajadas): somam-se linearmente, no pior caso.
- Total: soma das determinísticas + 6,6 × √(Σ Vrms²) das aleatórias.

---

## 2. Cadeia e pontos de controle

```
24 V ─► L9 (modo comum) ─► conversor ─[P1]─► filtro π ─[P2]─► ferrite ─► LDO ─[P3]─► trilho
                                              L5–L8 + 2×10 µF
                                              + C_d (100 µF Al)
```

| Ponto | Grandeza | Limite | Quem garante |
|---|---|---|---|
| P1: saída do conversor | Ondulação na frequência de chaveamento | ≤ 20 mVpp | Capacitores de saída (seção 4) |
| P2: entrada do LDO | Ondulação na frequência de chaveamento | ≤ 0,2 mVpp (atenuação ≥ 40 dB) | Filtro π (seção 5) |
| P2: entrada do LDO | Picos de comutação, BW 20 MHz | ≤ 5 mVpp | Ferrite + capacitores de baixa ESL + layout |
| P3: trilho | Total | Seção 1 | LDO + layout (seção 6) |

Os mesmos pontos valem para os ±15,5 V filtrados que alimentam o OPA552. Lá não há LDO: o filtro π é o último estágio antes do gerador (seção 6.4).

---

## 3. Fontes de ruído

| # | Fonte | Natureza | Faixa | Controle |
|---|---|---|---|---|
| 1 | Ondulação de comutação | Determinística | 400 kHz e harmônicas | Filtro π + PSRR do LDO |
| 2 | Picos de comutação (bordas de 5–20 ns e oscilações) | Determinística | 10–300 MHz | Ferrite, capacitores de baixa ESL, laço quente mínimo, BW de 20 MHz |
| 3 | Rajadas de Eco-mode em carga leve | Determinística | Áudio (centenas de Hz a dezenas de kHz) | PSRR do LDO em baixa frequência; indutor dimensionado (seção 7) |
| 4 | Ruído intrínseco do LDO | Aleatória | 10 Hz–20 MHz | Escolha do LDO (LT3045/LT3094); C_ADJ no LM317 |
| 5 | Ondulação do adaptador | Determinística | 120 Hz e comutação do adaptador (50–130 kHz (c)) | Malha do conversor + π + LDO |
| 6 | Corrente de modo comum do adaptador | Determinística | 60 Hz e comutação do adaptador | Choque de modo comum L9 (seção 8) |
| 7 | Queda no plano de terra | Determinística | Todas | Zonas no floorplan; correntes chaveadas confinadas (seção 9) |
| 8 | Acoplamento magnético no laço da ponta | Determinística | 400 kHz e acima | Indutores blindados, distância, mola de terra |

O piso de ruído do osciloscópio não é ruído da bancada, mas entra em toda medição. Ver a seção 10.

---

## 4. Ponto P1: saída dos conversores

Premissas: 400 kHz; L1–L4 de 33 µH (seção 7); capacitores de 10 µF / 50 V X7R 1210. A capacitância efetiva cai com a tensão DC: ≈ 8,5 µF em 6 V, ≈ 6 µF em 15,5 V e ≈ 5 µF em 18,5 V **(c)**.

Fórmulas:

- **Buck:** ΔI = (Vin − Vout) · D / (L · f), com D = Vout / Vin. A ondulação é ΔV ≈ ΔI / (8 · f · C).
- **Inversor:** o capacitor de saída sustenta sozinho a carga durante o tempo ligado, então ΔV ≈ I_out · D / (f · C), com D = |Vout| / (Vin + |Vout|).

| Conversor | Pior caso | ΔI_L (A) | C de saída | C efetivo (µF) | Ondulação em P1 (mVpp) |
|---|---|---:|---|---:|---:|
| U2 +15,5 V | Vin = 26,4 V | 0,49 | 2 × 10 µF | 12 | 12,6 |
| U3 −15,5 V | Vin = 21,6 V, 0,61 A | 0,68 | **6 × 10 µF** | 36 | 17,7 |
| U4 +6 V | Vin = 26,4 V | 0,35 | 2 × 10 µF | 17 | 6,4 |
| U5 rastreador (18,5 V) | Vin = 26,4 V | 0,42 | 2 × 10 µF | 10 | 13,1 |

O inversor é o caso crítico. Com 2 × 10 µF, a saída teria ≈ 53 mVpp, porque a corrente de saída é pulsada. Por isso ele leva **6 capacitores** na saída (R2).

---

## 5. Ponto P2: filtro π

### 5.1 Projeto

| Elemento | Valor | Função |
|---|---|---|
| C1 | Capacitores de saída do conversor | Primeiro "C" do π |
| L (L5–L8) | 4,7 µH, Isat ≥ 1 A, DCR ≤ 0,1 Ω | Atenuação da fundamental e das harmônicas |
| C2 | 2 × 10 µF / 50 V X7R | Segundo "C" do π |
| C_d | 100 µF / 35 V, eletrolítico de **alumínio**, ESR 0,2–1 Ω | Amortece a ressonância L-C2 |
| FB | Ferrite bead 600 Ω @ 100 MHz | Picos acima de 10 MHz |

Resposta calculada, com C2 = 12 µF efetivos, C_d = 100 µF e DCR de 50 mΩ:

| ESR de C_d | Pico de ressonância | Atenuação em 400 kHz |
|---|---:|---:|
| 0,02 Ω (polímero) | +10,0 dB em 6,8 kHz | 57 dB |
| 0,2 Ω | +2,5 dB | 51 dB |
| 0,3 Ω (≈ ótimo) | +1,5 dB | 51 dB |
| 1,0 Ω | +3,6 dB | 51 dB |

| Filtro | C2 efetivo (µF) | f0 (kHz) | Atenuação em 400 kHz | Ondulação em P2 (µVpp) |
|---|---:|---:|---:|---:|
| ±15,5 V (U2, U3) | 12 | 21,2 | 51 dB | U2: 35 · U3: 50 |
| +6 V → U8 (U4) | 17 | 17,8 | 54 dB | 13 |
| Rastreador (U5) | 10 | 23,2 | 50 dB | 44 |

Todos ficam abaixo de 0,2 mVpp, com folga de cerca de 10 dB.

### 5.2 Decisões

- **Ferrite bead não serve para 400 kHz.** A impedância especificada (600 Ω) vale em 100 MHz. Em 400 kHz, a bead é um indutor de poucos µH que ainda satura com a corrente DC. Por isso, a atenuação da fundamental fica com um indutor de verdade (L5–L8), e as beads ficam para os picos (R1).
- **Polímero não amortece.** Com ESR de 20 mΩ, a ressonância sobe 10 dB, dentro da faixa de áudio. Um eletrolítico de alumínio comum, barato e fácil de comprar, tem a ESR certa (R1).
- **Perdas.** Com 0,61 A e DCR de 0,1 Ω, cada indutor dissipa 37 mW e derruba 61 mV. É desprezível no orçamento de potência.
- **+3,3 V à parte.** O U10 (+3,3 V digital) é alimentado pelo +6 V por uma ferrite própria, e não pelo π do +5 V. Assim, os pulsos de corrente do RP2040 e do OLED não passam pelo trilho do aluno.

---

## 6. Ponto P3: trilhos

### 6.1 ±12 V (limite de 1.000 µVpp)

| # | Contribuição | Natureza | Alocação (µVpp) | Estimativa (µVpp) | Base |
|---|---|---|---:|---:|---|
| A1 | Ruído intrínseco do LDO, 10 Hz–20 MHz | Aleatória | 100 | ≈ 60 | 0,8 µVrms até 100 kHz (datasheet); 2 nV/√Hz até 20 MHz (conservador) → ≈ 9 µVrms |
| A2 | Ondulação em 400 kHz e harmônicas | Determinística | 50 | < 1 | P2 ≤ 50 µVpp; PSRR ≥ 60 dB (c) (datasheet: 76 dB em 1 MHz no LT3045, 74 dB no LT3094) |
| A3 | Picos de comutação | Determinística | 300 | ≤ 50 conduzido (c) | Ferrite + capacitores de baixa ESL; a parte irradiada depende do layout (seção 9) |
| A4 | Rajadas de Eco-mode | Determinística | 50 | < 1 | U2 e U3 não entram em Eco-mode em vazio com 33 µH (seção 7) |
| A5 | Ondulação do adaptador | Determinística | 50 | < 1 | Malha do conversor + π + PSRR > 100 dB em 120 Hz (c) |
| A6 | Modo comum e terra | Determinística | 250 | ≤ 50 com L9 (c) | Sem L9: até ≈ 500 (seção 8) |
| — | Margem | — | 200 | — | — |
| | **Total** | | **1.000** | **≈ 160 + irradiado** | |

Com o substituto TPS7A4701/TPS7A3301, A1 sobe para ≈ 70–120 µVpp (4–16 µVrms até 100 kHz). O total ainda fecha dentro da margem.

### 6.2 +5 V (limite de 5.000 µVpp)

| # | Contribuição | Alocação (µVpp) | Estimativa (µVpp) | Base |
|---|---|---:|---:|---|
| B1 | Ruído intrínseco do LDL1117 | 1.000 | ≤ 660 (c) | ≤ 100 µVrms (c) |
| B2 | Ondulação em 400 kHz | 500 | ≈ 1 | P2 ≈ 13 µVpp; PSRR ≥ 20 dB (c) |
| B3 | Picos de comutação | 1.500 | — | Layout |
| B4 | Acoplamento do domínio digital | 500 | — | U10 alimentado por ferrite própria (seção 5.2) |
| B5 | Modo comum e terra | 500 | — | Como A6 |
| — | Margem | 1.000 | — | — |
| | **Total** | **5.000** | | |

### 6.3 V_aj (limite de 2.000 µVpp)

| # | Contribuição | Alocação (µVpp) | Estimativa (µVpp) | Base |
|---|---|---:|---:|---|
| C1 | Ruído intrínseco do LM317 **com C_ADJ** | 400 | ≈ 250 (c) | Sem C_ADJ, o ruído vale ≈ 0,003 % de Vout: 450 µVrms ≈ **3.000 µVpp** em 15 V, acima do limite (R4) |
| C2 | Ondulação em 400 kHz | 100 | ≈ 4 | P2 ≈ 44 µVpp; PSRR ≥ 20 dB (c) |
| C3 | Rajadas de Eco-mode (U5 em vazio) | 200 | ≈ 30 (c) | Rajadas ≤ 50 mVpp (c); PSRR ≥ 65 dB com C_ADJ (c) |
| C4 | Picos de comutação | 500 | — | Layout |
| C5 | Modo comum e terra | 300 | — | Como A6 |
| — | Margem | 500 | — | — |
| | **Total** | **2.000** | | |

### 6.4 Saída do gerador (informativo)

O OPA552 é alimentado pelos ±15,5 V filtrados, sem LDO. O ganho de ruído do estágio é ≈ 5 (c), e a PSRR do OPA552 em 400 kHz é ≈ 30 dB (c), estimada como GBW/f = 12 MHz / 400 kHz.

| Contribuição na OUT | Com filtro π | Sem filtro π |
|---|---:|---:|
| Ondulação de 400 kHz pela alimentação | ≈ 8 µVpp | ≈ 2,8 mVpp |
| Ruído próprio do OPA552 (14 nV/√Hz (c) × 5, banda ≈ 3,8 MHz) | ≈ 0,9 mVpp (c) | ≈ 0,9 mVpp (c) |

Dois resultados:

- **O filtro π é indispensável nos ±15,5 V.** Sem ele, a ondulação de 400 kHz apareceria na saída do gerador com quase 3 mVpp, em qualquer amplitude.
- **O ruído próprio do estágio de saída domina em pequenas amplitudes.** Num sinal de 20 mVpp, ≈ 0,9 mVpp é 5 %, visível como "chuvisco". A proposta é um atenuador de −20 dB depois do OPA552, ligado abaixo de 2 Vpp (R6, etapa 6).

---

## 7. Eco-mode em carga leve

O TPS54360 pula pulsos (Eco-mode) quando o pico de corrente na chave fica abaixo de um limiar. O datasheet não dá esse limiar, mas dá um exemplo: Eco-mode abaixo de 24 mA com 8,2 µH, 600 kHz e 12 V → 5 V. Com essas condições, o limiar é ≈ 0,17 A de pico **(c)**. Em modo descontínuo, a corrente de carga no limiar cresce com L:

- **Buck:** I_lim = (I_pk² · L · f / 2) · Vin / ((Vin − Vout) · Vout).
- **Inversor:** I_lim = I_pk² · L · f / (2 · |Vout|).

| Conversor | Carga em vazio (mA) | Limiar com 47 µH (mA) | Limiar com **33 µH** (mA) | Situação com 33 µH |
|---|---:|---:|---:|---|
| U2 +15,5 V | ≈ 50 (LT3045 + cargas internas + OPA552) | ≈ 49 | ≈ 35 | PWM (margem de 1,4×) |
| U3 −15,5 V | ≈ 23 | ≈ 18 | ≈ 12 | PWM (margem de 1,9×) |
| U4 +6 V | ≈ 100–150 | ≈ 60 | ≈ 42 | PWM |
| U5 rastreador (V_aj = 0) | ≈ 5 | ≈ 91 | ≈ 64 | Eco-mode em vazio |

Conclusões:

- Com 47 µH, U2 ficaria em cima do limiar. Com **33 µH**, U2 e U3 operam em PWM fixo mesmo em vazio, e a ondulação em P1 continua abaixo de 20 mVpp (seção 4). A BOM passa a 33 µH (R5).
- U5 entra em Eco-mode em vazio. Isso é aceitável, porque o LM317 com C_ADJ rejeita as rajadas (C3 na seção 6.3) e o rastreador não alimenta mais nada.
- **Verificar em bancada** (etapa 2): o limiar é estimado. Se U2 ou U3 pularem pulsos, há duas saídas:
  - pré-carga de ≈ 10 mA no trilho afetado;
  - trocar o conversor por um com modo PWM forçado (FPWM) e sincronismo, como o LM76003.

---

## 8. Modo comum e laços de terra

**Corrente de modo comum do adaptador.** Adaptadores classe II têm um capacitor Y entre primário e secundário, da ordem de 1 nF (c). A bancada flutua até o aluno ligar a garra da ponta: aí a malha GND passa a ser referida ao terra do osciloscópio. Duas correntes circulam então pela bancada, pela blindagem da ponta e pelo terra da rede:

- a corrente de 60 Hz do capacitor Y, da ordem de dezenas de µA (c);
- os pulsos de corrente da comutação do adaptador, de alguns mA (c).

Na resistência da blindagem (≈ 0,1 Ω (c)), esses pulsos aparecem na tela como picos de até ≈ 0,5 mVpp (c).

**Solução:** choque de modo comum L9, de ≥ 1 mH e ≥ 2 A, junto ao J1 (R3). A impedância dele (≥ 600 Ω em 100 kHz, kΩ em MHz) reduz essa corrente em 20–40 dB.

**Laço com o USB.** O USB ligado a um PC aterrado fecha um segundo caminho de terra com o osciloscópio. Isso cria um laço que capta 60 Hz e o ruído do PC. Nas medições de ruído e nas aulas com sinais de poucos mV, desligue o USB ou use um isolador USB (ex.: módulo com ADuM3160). O manual do professor deve trazer esse alerta.

---

## 9. Regras para o floorplan e o layout

Estas regras foram aplicadas no [floorplan preliminar](floorplan-preliminar.md), que confere as distâncias, e valem para o layout (etapa 11):

1. **Zona chaveada** num canto, oposto à matriz e ao DDS. Indutores, diodos de roda livre e capacitores de entrada ficam a ≥ 50 mm (c) da matriz e do gerador.
2. **Laço quente mínimo** em cada conversor: capacitor de entrada cerâmico, VIN/SW do CI e diodo de roda livre no mesmo lado da placa, com retorno direto ao plano L2.
3. **Indutores blindados**, sem trilhas sensíveis embaixo nem ao lado.
4. **Filtros π e LDOs na fronteira** entre a zona chaveada e a analógica. Os trilhos de saída partem do LDO para a matriz sem voltar à zona chaveada.
5. **Plano L2 contínuo**, sem fendas sob o caminho dos trilhos. As correntes chaveadas fecham localmente, pelos capacitores de entrada, e não atravessam a matriz.
6. **L9 junto ao J1**, antes de qualquer outro componente.
7. **TP de cada trilho com um TPG a ≤ 5 mm**, para medir com a mola de terra, que é o método da seção 10.
8. **Sincronismo do inversor acoplado por 10 pF.** O GND do U3 está em −15,5 V, então o relógio de sincronismo chega ao RT/CLK por um capacitor de 10 pF, como o datasheet recomenda. O capacitor também resolve o deslocamento de nível.

---

## 10. Método de medição

O piso de ruído de osciloscópios de entrada, na escala mais sensível e com BW de 20 MHz, é de algumas centenas de µVpp (c), comparável ao limite de 1 mVpp. Por isso a medição precisa registrar o piso, no mesmo ponto e na mesma configuração:

1. Ponta ×1 com mola de terra no TPG ao lado do TP do trilho. A ponta ×1 já limita a banda a ≈ 6–10 MHz (c); mesmo assim, ligue o limite de 20 MHz do osciloscópio, para manter a medição comparável entre instrumentos.
2. **Piso:** encoste a ponta na própria mola, no mesmo TPG, e registre Vpp e Vrms com aquisição normal, sem média.
3. **Trilho:** meça o TP em vazio e a plena carga (carga resistiva). Varra pelo menos 10 ms/div (rajadas e 120 Hz) e 1 µs/div (400 kHz e picos).
4. **Resultado:**
   - componente aleatória: Vrms do trilho = √(Vrms medido² − Vrms do piso²);
   - componentes determinísticas: leia direto na tela, com disparo estável.
5. **Critério de aceite (±12 V):** resultado < 1 mVpp, com piso ≤ 0,3 mVpp. Se o piso for maior, use um pré-amplificador de baixo ruído ou um osciloscópio melhor.
6. USB desconectado (seção 8).

---

## 11. Pendências e decisões

| # | Item | Problema | Decisão / proposta | Situação | Afeta |
|---|---|---|---|---|---|
| R1 | Filtro π | As ferrite beads da BOM não atenuam 400 kHz, e o polímero não amortece o LC | Indutor de 4,7 µH (L5–L8) + C_d de alumínio 100 µF (ESR 0,2–1 Ω); beads ficam para os picos | **Aplicado** (BOM) | Etapa 2 |
| R2 | Critérios por ponto e saída do inversor | A porta da etapa 2 dizia só "ripple pré-LDO < 20 mVpp"; o inversor teria ≈ 53 mVpp com 2 capacitores | P1 ≤ 20 mVpp e P2 ≤ 0,2 mVpp; 6 × 10 µF na saída do U3 | **Aplicado** (BOM, sequência, CLAUDE.md) | Etapa 2 |
| R3 | Modo comum do adaptador | Pulsos de modo comum de até ≈ 0,5 mVpp (c) na medição | Choque L9 ≥ 1 mH / ≥ 2 A junto ao J1 | **Aplicado** (BOM) | Etapa 1 |
| R4 | C_ADJ no LM317 | Sem C_ADJ, o ruído da V_aj é ≈ 3 mVpp em 15 V | C_ADJ de 10 µF + diodo de descarga ADJ → OUT. O limitador de corrente atua no ADJ e precisa descarregar C_ADJ rápido o bastante num curto | Pendente | Etapa 4 |
| R5 | Eco-mode | Com 47 µH, U2 operaria no limiar do Eco-mode em vazio | L1–L4 = 33 µH; verificar o limiar em bancada; plano B: pré-carga ou LM76003 (FPWM) | **Aplicado** (BOM) | Etapa 2 |
| R6 | Ruído do gerador em pequena amplitude | ≈ 0,9 mVpp (c) de ruído próprio do OPA552, ou 5 % de um sinal de 20 mVpp | Atenuador de −20 dB depois do OPA552, ligado abaixo de 2 Vpp; muda a §4.3 do CLAUDE.md | Pendente | §4.3, etapa 6 |
| R7 | Método de medição | O piso do osciloscópio tem a mesma ordem do limite | Método da seção 10 | **Aplicado** (CLAUDE.md §8) | Etapa 12 |
| R8 | Relógio de sincronismo | Os pré-reguladores alimentam o RP2040, mas o sincronismo não pode depender do firmware; 400 kHz e harmônicas caem dentro da faixa do gerador (até 1 MHz) | Oscilador de 4 MHz (X2) + 74HC4017 (U25), independente do firmware; U2 e U3 em oposição de fase ([planejamento de frequências](planejamento-de-frequencias.md), F2) | **Resolvido** | Etapa 2 |

---

## 12. Conclusão

- Com a cadeia proposta, os ±12 V fecham em **≈ 160 µVpp** estimados sem o acoplamento irradiado, contra 1.000 µVpp. Ainda sobram 200 µVpp de margem e 300 µVpp alocados aos picos, que dependem do layout.
- O +5 V e a V_aj ficam folgados, desde que o LM317 tenha C_ADJ (R4).
- O que decide o resultado em bancada é o layout (seção 9) e o modo comum (seção 8), não a escolha do LDO. Por isso as regras da seção 9 entram no [floorplan preliminar](floorplan-preliminar.md).
