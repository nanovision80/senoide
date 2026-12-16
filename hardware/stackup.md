# Stackup de 4 camadas — Senoide SND-01

Etapa 0 da [sequência de projeto](sequencia-de-projeto.md). Status: **proposto. ST1 e ST2 aguardam aprovação (mudam a §5.1 do `CLAUDE.md`); ST3 aguarda a cotação; ST4–ST6 viram requisitos das etapas 3, 6, 8 e 11 (seção 10).**

Este documento define o empilhamento das 4 camadas da placa-base no fabricante de referência, a JLCPCB, escolhida porque monta SMT com peças do LCSC (`CLAUDE.md`, regra 8). Ele fixa a função de cada camada, as linhas de impedância controlada, o peso do cobre, o material e o acabamento. As entradas são:

- a seção 10 do [floorplan preliminar](floorplan-preliminar.md);
- as regras de layout da seção 9 do [orçamento de ruído](orcamento-de-ruido.md);
- as correntes e as dissipações do [orçamento de potência](orcamento-de-potencia.md).

A placa tem **350 × 280 mm** como premissa provisória, enquanto a FP1 do floorplan aguarda aprovação. Só o custo depende do tamanho (seção 9).

Os números das seções 3 e 7 saem de [`tools/calcular_stackup.py`](../tools/calcular_stackup.py). Para mudar uma premissa, edite o script e rode-o de novo.

> **Valores estimados.** As larguras de impedância vêm de fórmulas em forma fechada e servem para comparar os stackups; a largura final sai da calculadora de impedância da JLCPCB, na etapa 11. As capacidades do fabricante foram lidas nas páginas públicas da JLCPCB em 15/12/2026 e podem mudar. As linhas marcadas com **(c)** precisam de confirmação.

---

## 1. Entradas e requisitos

| Requisito | Origem |
|---|---|
| 4 camadas: L1 sinal, L2 GND contínuo, L3 alimentação, L4 sinal | CLAUDE.md §5.1 |
| FR-4 Tg 170, 1,6 mm, cobre de 1 oz nas camadas externas e de 2 oz nas internas, ENIG | CLAUDE.md §5.1 |
| Microstrip de 50 Ω com guarda de vias na saída do gerador | CLAUDE.md §5.1 |
| Par USB de 90 Ω diferencial (full speed) | Floorplan §10 |
| L2 contínuo, sem fendas; laço quente na L1, com retorno direto ao L2 | Orçamento de ruído §9, regras 2 e 5 |
| Correntes de até 1,42 A (entrada de 24 V) e 0,75 A (+6 V); trilhos de 0,2 a 0,6 A | Orçamento de potência §2–4 |
| OPA552 com 3,3 W e θJA ≤ 23 °C/W; LDOs de ±12 V com 1,4 W cada | Orçamento de potência §5 e P6 |
| 340 soquetes de 2 mm press-fit na matriz | BOM; etapa 8 |
| Placa de 350 × 280 mm (premissa provisória) | Floorplan, FP1 |
| Fabricação e montagem SMT na JLCPCB, com peças do LCSC | CLAUDE.md, regra 8 |

---

## 2. Capacidades do fabricante

JLCPCB, placa rígida de FR-4 com 4 camadas. Fontes: [capacidades de fabricação](https://jlcpcb.com/capabilities/pcb-capabilities), [capacidades de montagem](https://jlcpcb.com/capabilities/pcb-assembly-capabilities) e [stackups de impedância](https://jlcpcb.com/impedance), consultadas em 15/12/2026.

| Item | JLCPCB | Senoide | Situação |
|---|---|---|---|
| Tamanho máximo na fabricação | 663 × 593 mm | 350 × 280 mm | OK |
| Tamanho máximo na montagem SMT (placa única) | 460 × 500 mm (padrão); 470 × 500 mm (econômica) | 350 × 280 mm, sem painel | OK |
| Espessura | 0,4 a 2,0 mm; ±10 % a partir de 1,0 mm | 1,6 mm | OK |
| Cobre | Externo: 1 ou 2 oz. Interno: 0,5 oz (padrão), 1 ou 2 oz | 1 oz externo; 2 oz interno pela §5.1 | Ver ST1 |
| Calculadora de impedância | Cobre interno de 0,5 e 1 oz; com 2 oz, só pelo suporte | — | Ver ST1 |
| Tg | 135 (padrão até 6 camadas) e 155; o 170 só aparece a partir de 10 camadas (c) | 170 pela §5.1 | Ver ST2 |
| Acabamento | HASL, ENIG, OSP | ENIG | OK |
| Trilha e folga mínimas | 0,09 / 0,09 mm | 0,15 / 0,15 mm (seção 8) | OK |
| Via mínima | Furo de 0,15 mm, diâmetro de 0,25 mm | 0,3 / 0,6 mm (seção 8) | OK |
| Tolerância de furo metalizado | +0,13 / −0,08 mm. Press-fit: ±0,05 mm, com furo acabado de 0,55 a 2,0 mm, em multicamada com ENIG | Soquetes da matriz | Ver ST5 |
| Tolerância de impedância | ±10 % (±5 % sob pedido) | ±10 % | OK |

- **Tamanho (FP1).** A placa de 350 × 280 mm cabe nos limites de fabricação e de montagem SMT como placa única, sem painel. A margem livre de 8 mm do floorplan deixa espaço para a fixação na linha de montagem (c).
- **Preço.** Ainda não foi cotado. A cotação online fica na ST3, com os parâmetros da seção 9.

---

## 3. Escolha do stackup

A JLCPCB tem quatro stackups padrão de 4 camadas com 1,6 mm. Todos têm o mesmo arranjo: um pré-impregnado fino entre L1 e L2 e outro entre L3 e L4, com um núcleo grosso entre L2 e L3. O que muda é o pré-impregnado:

| Stackup | Pré-impregnado L1–L2: tipo · h (mm) · εr | Núcleo L2–L3 (mm) | 50 Ω: w (mm) | 90 Ω dif., s = 0,15: w (mm) | Laço quente (rel. 7628) | Diafonia a 0,5 / 1,0 mm (dB) | L1→L2 em 1 cm² (K/W) |
|---|---|---:|---:|---:|---:|---:|---:|
| JLC04161H-7628 | 7628 · 0,2104 · 4,40 | 1,065 | 0,37 | 0,27 | 1,00 | −16 / −27 | 7,0 |
| JLC04161H-2116 | 2116 · 0,1164 · 4,16 | 1,265 | 0,21 | 0,19 | 0,55 | −26 / −37 | 3,9 |
| **JLC04161H-3313** | **3313 · 0,0994 · 4,10** | **1,265** | **0,18** | **0,17** | **0,47** | **−28 / −40** | **3,3** |
| JLC04161H-1080 | 1080 · 0,0764 · 3,91 | 1,265 | 0,14 | 0,14 | 0,36 | −33 / −45 | 2,5 |

Larguras sem máscara de solda, por fórmula (c). Diafonia entre duas trilhas da L1, com a distância entre centros indicada.

- **Laço quente.** A indutância do laço de cada conversor, com retorno pelo L2, cresce com a distância h entre L1 e L2. Com o 3313, ela cai a 47 % da do 7628. A parcela dos picos de comutação que vem do laço quente cai na mesma proporção (c); esses picos têm 300 µVpp reservados no orçamento dos ±12 V (orçamento de ruído, §12).
- **Diafonia.** Entre duas trilhas da L1 a 0,5 mm entre centros, o acoplamento cai de −16 dB (7628) para −28 dB (3313). Isso conta onde a OUT, com até 20 Vpp, passa perto da cadeia do gerador, e entre as ligações dos nós da matriz.
- **Calor.** O pré-impregnado fino leva o calor da L1 para o L2 através do próprio dielétrico: 3,3 K/W por cm² no 3313, contra 7,0 K/W no 7628. Para comparar, uma via de 0,3 mm tem 220 K/W, e 16 delas em paralelo, 13,8 K/W.
- **Largura de 50 Ω.** Diminui com h. No 3313, com ≈ 0,18 mm, tem o dobro do mínimo do fabricante. No 1080, com ≈ 0,14 mm, a variação da corrosão pesa mais na impedância.

**Decisão: JLC04161H-3313.** O 3313 é o segundo pré-impregnado mais fino. Ele dá quase todo o ganho do 1080 em laço quente, diafonia e calor, e mantém a linha de 50 Ω com folga de fabricação. Como o fabricante escolhe o empilhamento quando o pedido não o especifica, o código do stackup vai no pedido (seção 9).

---

## 4. Stackup proposto

| Camada (KiCad) | Material | Espessura (mm) | εr | Função |
|---|---|---:|---:|---|
| F.Mask | Máscara de solda | ≈ 0,02 (c) | 3,8 (c) | — |
| **L1** (F.Cu) | Cobre, 1 oz | 0,035 | — | Componentes SMT, laços quentes, sinais rápidos, impedância controlada |
| | Pré-impregnado 3313 | 0,0994 | 4,1 | |
| **L2** (In1.Cu) | Cobre, 1 oz (ST1) | 0,030 (c) | — | GND contínuo |
| | Núcleo | 1,265 | 4,6 | |
| **L3** (In2.Cu) | Cobre, 1 oz (ST1) | 0,030 (c) | — | GND, com ilhas de alimentação |
| | Pré-impregnado 3313 | 0,0994 | 4,1 | |
| **L4** (B.Cu) | Cobre, 1 oz | 0,035 | — | Sinais lentos, ligações dos nós da matriz, pads ICT |
| B.Mask | Máscara de solda | ≈ 0,02 (c) | 3,8 (c) | — |
| **Total** | | **≈ 1,6** | | |

Com o cobre interno de 1 oz, o fabricante pode ajustar o núcleo para manter 1,6 mm (c).

---

## 5. Uso das camadas

O stackup forma **dois pares acoplados**: L1 com L2 e L4 com L3, cada par a 0,1 mm. Entre os pares fica o núcleo de 1,265 mm.

- **L1 sobre o L2.** O retorno de toda trilha da L1 corre no L2, 0,1 mm abaixo dela. Por isso a L1 recebe os laços quentes, os sinais rápidos e as linhas de impedância controlada.
- **L4 sobre a L3.** A L4 tem a L3 a 0,1 mm e o L2 a 1,4 mm. Para uma trilha da L4, a referência é a L3, e não o L2. Daí vêm três regras:
  - a L3 é **GND por padrão**, costurada ao L2. As **ilhas** de cobre ficam só para as redes de alimentação: trilhos, ±15,5 V, +6 V, +3,3 V e, dentro da zona chaveada, 24 V;
  - as trilhas da L4 correm sobre o GND da L3. Se uma delas precisar passar sobre uma ilha, cruza a borda em ângulo reto, e só se for um sinal lento;
  - sob a grade de nós e sob a coluna de medição, a L3 é só GND (floorplan, §10).
- **L2 e L3 quase não formam capacitância de plano** (≈ 3 pF/cm² através do núcleo). Em 400 kHz e na faixa do gerador, quem desacopla são os capacitores, como em qualquer placa analógica.

| Grupo | Exemplos | Camada |
|---|---|---|
| Laços quentes e nós de chaveamento | VIN e SW de U2–U5, D12–D15, capacitores de entrada | Só L1, com a menor área possível; nada embaixo na L4 (regra 3) |
| Sinais rápidos e relógios | SPI (≤ 5 MHz), relógio X1 do AD9833, X2 e saídas do U25, comparador e SYNC (< 20 ns) | Só L1 |
| Impedância controlada | OUT (50 Ω), par USB (90 Ω) | Só L1 |
| Cadeia analógica do gerador | AD9833 → filtro → MDAC → somador → OPA552 | L1 |
| Sinais lentos e de controle | I²C do OLED, encoder, teclas, LEDs, EN e PGOOD, leitura de V e I | L1 ou L4 |
| Ligações dos nós da matriz | 4 soquetes por nó | Cobre largo na L1 e na L4, em paralelo (etapa 8) |
| Alimentação | Dos LDOs às faixas de trilhos; ±15,5 V até o OPA552; +3,3 V até a IHM | Ilhas e trilhas largas na L3 (seção 7) |
| 24 V | Só dentro da zona chaveada | L1 e L3 |
| Pads de teste ICT | Pontos de bring-up sob a tampa | L4 |

Regras de plano:

1. **L2 sem trilhas e sem fendas.** Entre os antipads dos furos (soquetes, BNC, vias) fica pelo menos 0,5 mm de cobre. Uma fileira de antipads encostados equivale a uma fenda.
2. **Costura L2–L3.** Vias de GND a cada ≤ 10 mm ao longo da borda de cada ilha da L3, e em grade de ≤ 20 mm no resto da L3 (c). A zona chaveada leva também a costura de borda do §5.1.
3. **Nada na L4 sob os indutores L1–L4 nem sob os laços quentes** (regra 3 do orçamento de ruído).
4. **ESD.** O pré-impregnado de 0,1 mm não precisa isolar o surto de ±8 kV: o diodo de proteção junto do conector grampeia a tensão em dezenas de volts (c). A trilha do conector até o diodo fica curta e na L1.

---

## 6. Impedância controlada

As duas linhas controladas são **eletricamente curtas**:

- a microstrip da OUT tem ≤ 30 mm, e o gerador vai até 1 MHz;
- a borda mais rápida da bancada (SYNC, < 20 ns) só pediria linha casada acima de ≈ 0,5 m (c);
- o par USB full speed tem ≈ 30 mm.

O controle de impedância, portanto, não corrige reflexões. Ele entra no pedido porque não é cobrado em 4 camadas (c) e porque **trava o stackup 3313**. A largura de 50 Ω também não custa nada e deixa a saída pronta para uma revisão futura.

| Linha | Tipo | Camada e referência | Largura estimada | Regras |
|---|---|---|---|---|
| OUT (J4) e SYNC (J5) | Microstrip de 50 Ω | L1 sobre L2 | ≈ 0,18 mm (c) | Guarda de GND na L1 a ≥ 0,5 mm (≈ 5 h) da linha, com vias a cada ≤ 3 mm. A essa distância, a guarda não muda a impedância da microstrip (c) |
| USB D+ e D− | Par de 90 Ω diferencial | L1 sobre L2 | ≈ 0,13 a 0,17 mm, com folga de 0,15 mm (c) | Do J2 ao RP2040, passando pelo U15, sem vias; diferença de comprimento ≤ 1 mm |

- A máscara de solda baixa a impedância em 1 a 3 Ω (c). A largura final sai da calculadora da JLCPCB com máscara, na etapa 11.
- A guarda tem uma função própria: a OUT leva até 20 Vpp, e a −40 dB, a 1 mm de distância, ainda induziria ≈ 0,2 Vpp num nó de alta impedância vizinho.
- Corrente: a OUT conduz até 13 V / 50 Ω ≈ 0,26 A em curto, e a linha de 0,18 mm na L1 comporta 0,38 A (seção 7).

---

## 7. Cobre, material e acabamento

### 7.1 Peso do cobre (ST1)

Largura mínima de trilha para cada corrente de projeto:

| Rede | I (A) | Camada | L1/L4 1 oz (mm) | L3 0,5 oz (mm) | L3 1 oz (mm) | L3 2 oz (mm) |
|---|---:|---|---:|---:|---:|---:|
| 24 V de entrada (só na zona chaveada) | 1,42 | L1 e L3 | 0,49 | 2,92 | 1,48 | 0,74 |
| +6 V (saída do U4) | 0,75 | L1 e L3 | 0,20 | 1,21 | 0,61 | 0,31 |
| ±15,5 V (saída de U2 e U3) | 0,61 | L1 e L3 | 0,15 | 0,91 | 0,46 | 0,23 |
| +5 V do aluno (limite do U9) | 0,60 | L3 | 0,15 | 0,89 | 0,45 | 0,23 |
| ±12 V (ILIM) | 0,40 | L3 | 0,08 | 0,51 | 0,26 | 0,13 |
| OUT-PWR em curto (c) | 0,38 | L1 | 0,08 | 0,47 | 0,24 | 0,12 |
| V_aj (limite) | 0,20 | L3 | 0,03 | 0,20 | 0,10 | 0,05 |

IPC-2221 com elevação de 10 °C. Nas camadas internas, a norma é conservadora.

Com 1 oz interno, a trilha mais larga da L3 é a do 24 V (1,48 mm), que fica dentro da zona chaveada como polígono. Os trilhos do aluno pedem ≤ 0,5 mm. **A corrente não exige cobre de 2 oz.**

Resistência de espalhamento no cobre, em torno do OPA552 e dos LDOs, com as quatro camadas ligadas por vias:

| Cobre interno | Cobre total (µm) | OPA552 (DDPAK-7): R espalh. 5,0→25 mm (K/W) | ΔT a 3,3 W (°C) | LT3045 / LT3094 (DFN-10): R espalh. 1,5→15 mm (K/W) | ΔT a 1,4 W (°C) |
|---|---:|---:|---:|---:|---:|
| 0,5 oz (padrão JLCPCB) | 100 | 6,6 | 21,9 | 9,5 | 13,3 |
| 1 oz | 130 | 5,1 | 16,9 | 7,3 | 10,3 |
| 2 oz (§5.1 atual) | 190 | 3,5 | 11,6 | 5,0 | 7,0 |

Trocar 1 oz por 2 oz no cobre interno reduz o ΔT de espalhamento do OPA552 em ≈ 5 °C e o dos LDOs em ≈ 3 °C. Isso é pouco frente ao que falta ao OPA552: o θJA ≤ 23 °C/W pede dissipador ou uma área grande de cobre (P6), porque o termo dominante é a troca de calor com o ar, e não o espalhamento.

**Proposta ST1: cobre interno de 1 oz, em vez de 2 oz.**

- A corrente não pede 2 oz, e o ganho térmico é de 3 a 5 °C.
- A calculadora de impedância da JLCPCB só cobre 0,5 e 1 oz internos; com 2 oz, o stackup depende do suporte.
- No mercado, 2 oz interno encarece a placa em 15 a 25 % (c). Também há relatos de que a JLCPCB não faz a montagem SMT em placas com cobre de 2 oz (c).
- Frente ao padrão de 0,5 oz, o cobre de 1 oz ganha ≈ 5 °C no OPA552 e dobra a seção do L2, por um acréscimo pequeno no preço (c).

### 7.2 Material (ST2)

- Na JLCPCB, o Tg 170 não aparece para 4 camadas (c). O padrão é Tg 135, e a opção é Tg 155.
- O ponto mais quente da placa fica sob o OPA552: junção ≤ 125 °C (P6) e placa a ≈ 100–110 °C (c). O Tg 155 deixa ≈ 45 °C de margem. O Tg 135 deixa ≈ 25 °C, pouco para 2 h a plena carga e para a soldagem manual de centenas de pinos THT.

**Proposta ST2: FR-4 com Tg ≥ 150 (Tg 155 na JLCPCB).** Num fabricante que ofereça Tg 170 em 4 camadas, mantém-se o Tg 170.

### 7.3 Acabamento e espessura

- **ENIG fica.** Na JLCPCB, a tolerância de press-fit de ±0,05 mm só é oferecida com ENIG em multicamada. O ENIG também dá pads planos para o QFN do RP2040 e os DFN dos LDOs, e não oxida nos pads ICT nem nos TPs.
- **1,6 mm fica.** É a espessura para a qual soquetes press-fit e BNC de PCB costumam ser feitos (c). Uma placa de 2,0 mm teria quase o dobro da rigidez, mas a rigidez já vem dos espaçadores M3 (FP7). Eles também corrigem o empeno: os 0,75 % admitidos pela IPC-6012 em placas com SMT dão até ≈ 2,6 mm em 350 mm (c).

---

## 8. Configuração no KiCad e regras de partida

Na etapa 11, o stackup da seção 4 entra em *Board Setup → Physical Stackup*, e as regras abaixo em *Design Rules* e *Net Classes*. São valores de partida, dentro das capacidades da seção 2 e sem custo extra:

| Classe de rede | Trilha (mm) | Folga (mm) | Via: furo / diâmetro (mm) | Redes |
|---|---|---:|---|---|
| Default | 0,20 | 0,15 | 0,3 / 0,6 | Sinais |
| Potência | ≥ 0,5 na L3; ≥ 0,3 na L1 e na L4 | 0,20 | 0,3 / 0,6, em grupos | Trilhos, ±15,5 V, +6 V, +3,3 V |
| Entrada | Polígono, ≥ 1,5 | 0,30 | 0,3 / 0,6, em grupos | 24 V, VIN e SW dos conversores |
| Z50 | Da calculadora (≈ 0,18) | 0,5 até a guarda | — | OUT, SYNC |
| USB | Par, da calculadora | — | — | USB_DP, USB_DM |

- **Trilha e folga mínimas:** 0,15 / 0,15 mm, só no fan-out do RP2040 (QFN-56 com passo de 0,4 mm).
- **Cobre até a borda da placa:** ≥ 0,5 mm.
- **Redes acima de 30 V.** O nó SW do inversor U3 fica até ≈ 40 V acima do −15,5 V. Entre cobre exposto de redes com essa diferença, a folga é de ≥ 0,6 mm (IPC-2221, B2). Sob a máscara, 0,2 mm bastam (B4).

---

## 9. Pedido e custo

Parâmetros da cotação e do pedido na JLCPCB:

| Parâmetro | Valor |
|---|---|
| Material | FR-4, Tg 155 (ST2) |
| Camadas | 4 |
| Dimensões | 350 × 280 mm (FP1) |
| Quantidade | 5 (protótipo, etapa 12) e 20 (lote) |
| Espessura | 1,6 mm |
| Controle de impedância | Sim, JLC04161H-3313 |
| Cobre externo / interno | 1 oz / 1 oz (ST1) |
| Acabamento | ENIG |
| Vias | Cobertas por máscara; vias em pad térmico conforme a ST4 |
| Furos press-fit | Tolerância de ±0,05 mm, se o soquete da etapa 8 couber na faixa de 0,55 a 2,0 mm (ST5) |
| Número do pedido | Em local definido na serigrafia, ou removido (ST6) |
| Montagem | SMT padrão, placa única; THT manual (BOM) |

**Custo.**

- A BOM estima a PCB em R$ 210 por placa de 300 × 220 mm (lote de 20), e a FP1 acrescenta ≈ R$ 100 pela área (c).
- O stackup proposto não aumenta essa estimativa. O Tg 155 e o cobre interno de 1 oz custam menos que o Tg 170 e o cobre de 2 oz da §5.1, e o controle de impedância não é cobrado em 4 camadas (c).
- A ST3 é a cotação online com os parâmetros acima: 5 e 20 placas de 350 × 280 mm e, para comparar, de 300 × 220 mm. O resultado fecha o custo da FP1 e atualiza o `tools/gerar_bom.py`.

---

## 10. Pendências e decisões

| # | Item | Problema | Decisão / proposta | Situação | Afeta |
|---|---|---|---|---|---|
| ST1 | Cobre interno | O cobre de 2 oz da §5.1 não é exigido pela corrente e só ganha 3 a 5 °C de espalhamento. Fica fora da calculadora de impedância da JLCPCB e encarece a placa (c) | **1 oz** no L2 e na L3 (o padrão do fabricante é 0,5 oz) | Pendente: muda §5.1 | §5.1, pedido |
| ST2 | Tg | O Tg 170 não é oferecido em 4 camadas na JLCPCB (c) | **FR-4 com Tg ≥ 150** (Tg 155 na JLCPCB); Tg 170 onde houver | Pendente: muda §5.1 | §5.1, BOM (descrição da PCB) |
| ST3 | Preço | A cotação online não foi feita | Cotar 5 e 20 placas com os parâmetros da seção 9, em 350 × 280 e em 300 × 220 mm | Pendente | FP1, BOM |
| ST4 | Vias no pad térmico | Vias abertas no pad exposto dos LDOs (DFN) e do OPA552 puxam a solda do pad | Vias de 0,3 mm cobertas na face inferior, ou preenchidas e tampadas, com custo extra (c) | Requisito | Etapas 3 e 6 |
| ST5 | Furo dos soquetes press-fit | A tolerância de ±0,05 mm só vale para furos acabados de 0,55 a 2,0 mm | Conferir o furo do soquete escolhido. Fora da faixa, usar soquete soldado ou combinar a tolerância com o fabricante | Requisito | Etapa 8 |
| ST6 | Número do pedido | O fabricante imprime um código na serigrafia | Reservar um local longe dos esquemas didáticos, ou pagar a remoção | Requisito | Etapa 11 |

---

## 11. Conclusão

- **Stackup:** JLC04161H-3313, com 1,6 mm e pré-impregnado de 0,1 mm entre L1–L2 e entre L3–L4. Frente ao 7628, reduz o laço quente a 47 % e a diafonia em 12 dB, e leva o calor da L1 ao L2 com metade da resistência térmica.
- **Camadas:** L1 sobre L2 para tudo o que é rápido ou quente. A L3 é GND por padrão, com ilhas de alimentação, porque é ela a referência da L4.
- **Impedância:** OUT e SYNC em 50 Ω (≈ 0,18 mm) e USB em 90 Ω diferencial, todos na L1. As linhas são eletricamente curtas; o controle de impedância serve para travar o stackup no pedido.
- **Tamanho:** a placa de 350 × 280 mm cabe nos limites de fabricação e de montagem SMT da JLCPCB. O preço ainda depende da cotação (ST3).
- **Pendente:** ST1 (cobre interno de 1 oz) e ST2 (Tg 155) mudam a §5.1 e aguardam aprovação.
- Com o stackup, os itens da etapa 0 estão completos. A porta de aceite espera a aprovação de FP1, FP2, ST1 e ST2.
