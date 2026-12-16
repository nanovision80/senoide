# Floorplan preliminar — Senoide SND-01

Etapa 0 da [sequência de projeto](sequencia-de-projeto.md). Status: **proposto. FP1 e FP2 aguardam aprovação (mudam a §5.1 do `CLAUDE.md`); FP3 aplicado; FP4–FP7 viram requisitos das etapas 1, 8, 9 e 11 (seção 12).**

Este documento distribui as zonas da placa-base. Nele se aplicam as regras de layout da seção 9 do [orçamento de ruído](orcamento-de-ruido.md), o relógio e as regras digitais do [planejamento de frequências](planejamento-de-frequencias.md) e os pontos quentes do [orçamento de potência](orcamento-de-potencia.md). A especificação normativa está no [`CLAUDE.md`](../CLAUDE.md).

A geometria é gerada por [`tools/gerar_floorplan.py`](../tools/gerar_floorplan.py). O script desenha a placa em escala ([`floorplan-preliminar.svg`](floorplan-preliminar.svg)) e calcula as distâncias da seção 11. Para mudar uma zona, edite o script e rode-o de novo, em vez de editar o SVG.

> **Valores estimados.** As áreas das zonas, as dimensões de conectores e módulos e a altura dos componentes são estimativas de projeto. As linhas marcadas com **(c)** precisam de confirmação no layout (etapa 11) ou na etapa do componente.

![Floorplan preliminar da placa-base, em escala](floorplan-preliminar.svg)

---

## 1. Entradas e requisitos

| Requisito | Origem |
|---|---|
| Matriz 10 × 7 nós, passo de 19,05 mm, 5 trilhos de borda, coordenadas A1…J7 | CLAUDE.md §4.5 |
| Zona chaveada num canto; indutores, diodos de roda livre e capacitores de entrada a ≥ 50 mm (c) da matriz e do gerador | Orçamento de ruído §9, regra 1 |
| Laço quente mínimo; indutores blindados sem trilhas sensíveis por perto | Regras 2 e 3 |
| Filtros π e LDOs na fronteira; trilhos saem do LDO para a matriz sem voltar à zona chaveada | Regra 4 |
| Plano L2 contínuo, sem fendas | Regra 5 |
| L9 junto ao J1, antes de qualquer outro componente | Regra 6 |
| TP de cada trilho com TPG a ≤ 5 mm | Regra 7 |
| X2 + U25 dentro da zona chaveada | Planejamento de frequências, F2 |
| SPI longe do filtro de reconstrução e do OPA552; OLED longe da matriz; calibrador com bordas lentas perto dos BNCs | Planejamento de frequências, F7 |
| Superfície acessível ≤ 45 °C; OPA552 sob a tampa ou longe das superfícies tocáveis | CLAUDE.md §8; orçamento de potência, P6 |
| DIPs de falha sob a tampa, acessíveis só ao professor | CLAUDE.md §4.7 e §5.2 |

---

## 2. Orçamento de área

Área que cada zona precisa, estimada com as dimensões dos componentes da BOM e com espaço para roteamento interno:

| Zona | Conteúdo | Área necessária (mm²) |
|---|---|---:|
| Matriz + trilhos | Grade de 190,5 × 133,35 mm, 5 trilhos, coordenadas | 40.700 |
| Blocos A–E | 5 × (circuito THT, esquema serigrafado, soquetes, TPs, DIP) | 12.300 |
| IHM + digital | OLED (36 × 34 mm), encoder, 3 teclas, RP2040, USB-C, SWD, calibrador | 6.500 |
| Cadeia de sinal do gerador | AD9833, filtro elíptico, MDAC, DAC, 2 × OPA2192, comparador, SYNC | 2.300 |
| Estágio de saída do gerador | OPA552 com cobre térmico, T1, 50 Ω, OUT, OUT-PWR, OUT-ISO | 4.300 |
| Fronteira | U6–U10 com cobre térmico, LM317 + HS1, U12, knobs V e I, LEDs | 4.000 |
| Zona chaveada + entrada | 4 conversores, filtros π, relógio, proteção de entrada | 5.600 |
| Medição | 4 BNC de ângulo reto, ESD, soquetes CH | 3.000 |
| **Soma** | | **≈ 78.700** |

| Placa | Área útil, dentro da margem de 8 mm (mm²) | Ocupação |
|---|---:|---:|
| 300 × 220 mm (§5.1 atual) | 57.936 | **136 %** |
| **350 × 280 mm (proposta)** | **88.176** | **89 %** |

**A placa de 300 × 220 mm não comporta a bancada especificada.** A soma das zonas passa 36 % da área útil, antes de contar os corredores entre zonas. Com 350 × 280 mm, sobram 11 % para corredores de roteamento e folgas.

A matriz 8 × 6, uma das alavancas de redução de custo do `CLAUDE.md` §7, não resolve:

- ela economiza ≈ 10.700 mm², mas a soma (≈ 68.000 mm²) ainda passa da área útil de 300 × 220 mm;
- neste arranjo, a placa nem encolheria. A largura é fixada pela faixa dos blocos A–E, e a altura, pela coluna esquerda (264 mm).

Por isso a proposta mantém a matriz 10 × 7 (FP1).

---

## 3. Arranjo proposto

Vista de cima, com o aluno na borda de baixo (frente):

```
                     FUNDO: J1 (24 V) e SW1
 ┌────────────────────────┬─────────────────────────────────────────────┐
 │ ZONA CHAVEADA  ENTRADA │  A        B        C        D        E      │
 │ U2–U5, L1–L4   L9, F1  │ ▓▓▓▓▓▓▓▓▓▓ DIPs sob a faixa opaca ▓▓▓▓▓▓▓▓▓ │
 │ filtros π      U1 + Q1 │  blocos fixos: circuito, esquema e TPs      │
 ├──────────────┬──────┬──┴──────────────────────────────────┬──────────┤
 │ FRONTEIRA:   │ V  I │ V_aj ○ ○ ○ ○ ○ ○ ○ ○ ○ ○        TP  │ MEDIÇÃO  │
 │ LDOs, LM317  │knobs │ +5    ○ ○ ○ ○ ○ ○ ○ ○ ○ ○       TP  │          │
 │ e HS1        │      │ +12  ○ ○ ○ ○ ○ ○ ○ ○ ○ ○        TP  │ CH1 ─────┼─► BNC
 ├──────────────┤ OUT  │    A  B  C  D  E  F  G  H  I  J     │          │
 │ SAÍDA:       │ PWR  │ 1  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·     │          │
◄┼ OUT  OPA552  │ ISO  │ 2  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·     │ CH2 ─────┼─► BNC
 │ e T1         │      │ 3  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·     │          │
 ├──────────────┴──────┤    MATRIZ 10 × 7 nós (2 mm)         │ CH3 ─────┼─► BNC
◄┼ SYNC  CADEIA DE     │ 5  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·     │          │
 │ SINAL DO GERADOR    │ 6  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·     │ CH4 ─────┼─► BNC
 ├─────────────────────┤ 7  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·     │          │
 │ IHM: OLED, encoder  │ GND  ○ ○ ○ ○ ○ ○ ○ ○ ○ ○        TP  │          │
◄┼ USB  teclas    CAL  │ −12   ○ ○ ○ ○ ○ ○ ○ ○ ○ ○       TP  │          │
 └─────────────────────┴─────────────────────────────────────┴──────────┘
                     FRENTE: lado do aluno
```

Princípios do arranjo:

1. **O sinal atravessa a bancada da esquerda para a direita**, como num esquemático. O gerador entra pela esquerda da matriz (OUT-PWR e OUT-ISO), e a medição sai pela direita (CH1–CH4).
2. **Energia e calor ficam juntos, no fundo à esquerda, sob uma só tampa**: a zona chaveada no canto, os LDOs na fronteira e o estágio de saída do gerador logo à frente deles.
3. **A matriz fica na frente, perto do aluno.** Os blocos A–E, usados só em alguns experimentos (05 e 18), ficam no fundo.
4. **A região mais silenciosa fica com a medição.** A borda direita está a 240 mm dos laços quentes e a 222 mm do gerador e do digital.
5. **A borda da frente fica livre** para o apoio das mãos. Os cabos saem pelas laterais e pelo fundo.

Coordenadas em mm, com origem no canto frontal esquerdo da placa (X para a direita, Y para o fundo):

| Zona | X | Y | Conteúdo |
|---|---|---|---|
| IHM + digital | 8–92 | 8–88 | DISP1, ENC1, SW2–SW4, LED1, U13, U14, Y1, J2 (USB-C), U15, J3 (SWD), calibrador (U23, U24, TP CAL) |
| Cadeia de sinal do gerador | 8–92 | 88–124 | U16, X1, filtro elíptico, U17, U18, U19, U20, U22, J5 (SYNC); TPs DDS e FILTRO |
| Estágio de saída | 8–66 | 124–176 | U21 com cobre térmico, resistor de 50 Ω, T1, J4 (OUT) |
| Fronteira | 8–66 | 176–222 | U6, U7, U8, U9, U10, U11 + HS1, U12, Q2, Q7 |
| Faixa de acesso | 66–92 | 124–222 | J6 (OUT-PWR), J11 (OUT-ISO), jumper 50 Ω/0 Ω, RV1 (V), RV2 (I) |
| LEDs dos trilhos | 94–124 | 204–220 | LED2–LED5 e Q3–Q6, junto à ponta esquerda dos trilhos |
| Zona chaveada | 8–76 | 222–272 | U2–U5, L1–L4, D12–D15, capacitores de entrada, X2 + U25; saídas e filtros π na faixa da frente (Y 222–236) |
| Entrada | 80–120 | 222–272 | J1, L9, F1, D1, U1 + Q1, SW1 |
| Matriz + trilhos | 98–308 | 8–202 | 70 nós, 5 trilhos, TPs dos trilhos na ponta direita |
| Medição | 314–342 | 8–202 | J7–J10 (CH1–CH4), proteção ESD, soquetes CH |
| Blocos A–E | 126–342 | 208–272 | 5 blocos de 38,4 × 64 mm; DIPs SW5–SW9 no fundo (Y 253–271) |

---

## 4. Matriz e trilhos

- **Grade.** 190,5 × 133,35 mm. O A1 fica no fundo à esquerda e o J7 na frente à direita, como no manual: a linha 1 corresponde ao alto do esquema no papel.
- **Posição dos trilhos.**
  - No fundo: +12 V (interno), +5 V e V_aj.
  - Na frente: GND (interno) e −12 V.
  - É a convenção do esquemático: tensões positivas em cima, terra e negativa embaixo.
- **Trilho interno a um passo da borda.** O trilho interno de cada lado fica a 19,05 mm dos nós da linha de borda. Assim, um portador simples liga direto um nó da linha 1 ao +12 V ou um nó da linha 7 ao GND.
- **Defasagem.** Os trilhos ficam a 9,525 mm um do outro. O +5 V e o −12 V ficam defasados de meio passo, o que leva a distância entre plugues vizinhos a 13,5 mm.
- **Ponta esquerda livre.** Os soquetes começam na coluna A, e a ponta esquerda dos trilhos leva só a etiqueta e a cor. O soquete mais próximo dos laços quentes (V_aj, coluna A) fica a 56 mm deles.
- **TPs dos trilhos na ponta direita**, a mais de 200 mm da zona chaveada. Eles medem o trilho no ponto mais distante do LDO, que é o pior caso de queda e de captação.
- **Apoio.** Quatro furos M3 nos cantos das células (entre as colunas C/D e G/H e entre as linhas 2/3 e 5/6) recebem espaçadores até a base. Assim, a força de inserção dos plugues não flexiona a placa.
- **Contagem.** O desenho mostra 10 soquetes por trilho, um por coluna. A BOM conta 12 por trilho; o número final sai na etapa 8.

---

## 5. Energia: zona chaveada e fronteira

- **Zona chaveada no canto traseiro esquerdo.**
  - Os laços quentes e os indutores L1–L4 ficam no fundo (Y ≥ 236), com os quatro conversores lado a lado. O eletrolítico de entrada também fica ali, junto dos cerâmicos.
  - As saídas dos conversores e os filtros π ocupam a faixa da frente da zona (Y 222–236), voltados para os LDOs (regra 4).
- **Entrada à direita da zona.** O J1 fica no fundo, e o L9 vem logo depois dele (regra 6), seguido de F1, D1 e U1 + Q1. O laço de 24 V (adaptador → L9 → capacitores de entrada) não sai do canto.
- **Relógio.** X2 + U25 ficam junto aos pinos RT/CLK dos conversores, com os capacitores de 10 pF ao lado de cada CI (F2).
- **Fronteira.**
  - Os LDOs U6 e U7 têm cobre térmico próprio, e o LM317 vai no HS1.
  - Os trilhos saem pela direita da fronteira direto para a faixa de trilhos do fundo da matriz.
  - O −12 V desce pelo L3, no corredor de 6 mm entre a coluna esquerda e a matriz, até a faixa da frente.
- **±15,5 V filtrados.** Vão dos filtros π ao OPA552 pelo L3, num percurso de ≈ 60–100 mm.
- **+3,3 V.** O U10 fica na fronteira, com ferrite própria (orçamento de ruído, §5.2), e alimenta a IHM pelo L3.
- **Comandos fora da tampa.** Os knobs V e I (RV1, RV2) ficam na faixa de acesso, e os LEDs dos trilhos, junto à entrada dos trilhos na matriz.

---

## 6. Gerador e IHM

- **Cadeia da frente para o fundo:** RP2040 → AD9833 → filtro → MDAC → offset → OPA552 → saídas.
  - O SPI só cruza a divisa entre a IHM e a cadeia (Y = 88). Ele entra pela frente da zona, longe do filtro e do OPA552 (F7).
  - A cadeia de sinal fica a 112 mm dos laços quentes, e o estágio de saída, a 60 mm.
- **OUT e SYNC.** J4 e J5 ficam na borda esquerda, a ≤ 30 mm do OPA552 e do comparador, então a microstrip de 50 Ω é curta.
- **OUT-PWR e OUT-ISO.** J6 e J11 ficam na faixa de acesso, ao lado das linhas 2–4 da matriz: o cabo até o circuito tem poucos centímetros.
- **T1.**
  - Fica no fundo do estágio de saída, longe da cadeia de sinal, e a 59 mm do soquete mais próximo da matriz.
  - A orientação do núcleo EI se define na etapa 6, para reduzir o acoplamento de 50/60 Hz com a matriz (c).
- **OPA552.** O cobre térmico fica na frente do estágio de saída. Os resistores de precisão do somador de offset ficam na borda da frente da cadeia, longe do calor (c).
- **IHM na frente, à esquerda.**
  - OLED, encoder e teclas ficam ao alcance da mão.
  - O RP2040 fica no canto, com o USB-C na borda esquerda. O retorno digital se fecha no canto, a 65 mm do soquete mais próximo da matriz.
  - O OLED fica a 61 mm da matriz (F7).
- **Calibrador.** U23 e U24 ficam junto do RP2040, então o PWM de 1 kHz não atravessa a placa. O TP CAL e o seu TPG ficam na frente da IHM, ao lado da matriz.
- **TPs didáticos da cadeia.** O TP DDS (saída bruta do AD9833) e o TP FILTRO (depois do filtro elíptico) ficam na borda direita da cadeia, fora da tampa. Com eles, o aluno vê o efeito do filtro de reconstrução.

---

## 7. Medição e test points

- **CH1–CH4.**
  - São BNC de ângulo reto na borda direita. O soquete CH de cada canal fica ao lado da coluna J da matriz.
  - O roteamento até o nó (§4.4) parte desse soquete; a forma (jumper ou cabo de 2 mm) se define na etapa 7.
- **Distribuição dos 40 TP e 20 TPG** (preliminar; fecha na etapa 7):

| Grupo | TP | TPG | Onde |
|---|---:|---:|---|
| Blocos A–E | 25 (5 por bloco) | 10 (2 por bloco) | Em cada bloco, fora da faixa opaca |
| Trilhos +12, +5, V_aj, −12 | 4 | 2 | Ponta direita dos trilhos |
| Cadeia do gerador (DDS, FILTRO) | 2 | 1 | Borda direita da cadeia, fora da tampa |
| Calibrador (CAL) | 1 | 1 | Frente da IHM |
| Reserva | 8 | 6 | A distribuir na etapa 7 (ex.: CH1–CH4 e pontos de manutenção) |
| **Total** | **40** | **20** | |

Os pontos de bring-up que ficam sob a tampa (±15,5 V filtrados, +6 V, +3,3 V, saídas dos conversores) usam os pads ICT da face inferior, e não TPs de laço.

---

## 8. Térmica e tampa

Pontos quentes, do [orçamento de potência](orcamento-de-potencia.md):

| Peça | Dissipação normal | Em curto | Zona |
|---|---:|---:|---|
| U21 OPA552 | 3,3 W | ≈ 5,9 W (c) | Estágio de saída |
| U6, U7 (LT3045, LT3094) | 1,4 W cada | 6,2 W cada sem o hiccup (P4) | Fronteira |
| U2–U5 (perdas) | 3,3 W no total | — | Zona chaveada |
| U8, U10 | 1,0 W no total | — | Fronteira |
| U11 LM317 | 0,57 W | ≈ 0,6 W | Fronteira |
| Resistor de 50 Ω da OUT | — | até 3,4 W (P7) | Estágio de saída |

Somam ≈ 11 W, todos sob a tampa.

- **Tampa em L, numa só peça, com uma trava Allen** (15.700 mm²). Ela cobre:
  - o estágio de saída e a fronteira, menos a faixa de acesso;
  - a zona chaveada e a entrada;
  - a faixa das DIPs.
- **Fora da tampa** ficam a IHM, a cadeia de sinal (não esquenta e tem TPs didáticos), a faixa de acesso, os LEDs, a matriz, os blocos (menos as DIPs) e a medição.
- **Altura.** A tampa fica a ≥ 30 mm da placa (c), por causa de T1 e HS1.
- **Ventilação.** A tampa leva fendas cortadas a laser sobre a zona chaveada, a fronteira e o OPA552. O ensaio térmico (2 h a 35 °C) é feito com a tampa fechada.
- **Faixa opaca sobre as DIPs** (FP3): película ou pintura na face interna da tampa. Sem ela, a tampa transparente mostraria aos alunos quais falhas estão ligadas.
- Com o OPA552 sob a tampa, a parte de **posição** da pendência P6 do orçamento de potência fica resolvida. O dissipador e a limitação de corrente continuam pendentes para a etapa 6.

---

## 9. Bordas, conectores e fixação

| Borda | Conectores |
|---|---|
| Esquerda | J2 (USB-C), na frente; J5 (SYNC); J4 (OUT) |
| Fundo | J1 (24 V) e SW1, no canto esquerdo |
| Direita | J7–J10 (CH1–CH4) |
| Frente | Nenhum: apoio das mãos |

- **SW1.** Como interrompe a corrente de entrada (até 1,42 A), ele fica junto do J1, no canto do fundo. A FP4 propõe um comando de baixa corrente, para levá-lo à IHM.
- **Furos de fixação (16 × M3):**
  - 8 na margem: cantos e meio das bordas, entre os conectores;
  - 4 na matriz;
  - 2 entre os blocos;
  - 1 na IHM, de apoio ao encoder e às teclas;
  - 1 na entrada, de apoio ao J1.
- **Face inferior.** Só pads ICT e pinos THT. A placa fica sobre espaçadores na moldura.

---

## 10. Camadas por zona (entrada para o stackup)

| Camada | Uso |
|---|---|
| L1 | Componentes e sinais. Os laços quentes ficam na L1, com retorno direto ao L2 (regra 2) |
| L2 | GND contínuo na placa inteira, sem trilhas nem fendas (regra 5) |
| L3 | Alimentação: 24 V só dentro da zona chaveada; ±15,5 V filtrados dos filtros π aos LDOs e ao OPA552; trilhos dos LDOs até as faixas de trilhos e os blocos; +3,3 V até a IHM. Sob a grade de nós e a medição, cobre de GND costurado ao L2 (c) |
| L4 | Sinais lentos e ligações dos nós da matriz. Nenhuma trilha sob os indutores dos conversores (regra 3) |

A zona chaveada leva via-stitching na borda (§5.1).

**Impedância controlada.** A microstrip da OUT tem ≤ 30 mm, e as bordas mais rápidas da bancada (SYNC, < 20 ns) cabem em linhas eletricamente curtas. O único sinal que ganha com impedância controlada é o par USB (90 Ω diferencial, full speed). O empilhamento, as larguras e o uso detalhado das camadas estão no [stackup](stackup.md).

---

## 11. Verificação das regras

Distâncias calculadas por `tools/gerar_floorplan.py`, da borda da zona até a borda da outra zona ou até o soquete mais próximo:

| Verificação | Distância (mm) | Alvo (mm) |
|---|---:|---|
| Laços quentes → soquete mais próximo da matriz (nós e trilhos) | 56 | ≥ 50 |
| Laços quentes → cadeia de sinal do gerador | 112 | ≥ 50 |
| Laços quentes → estágio de saída do gerador | 60 | ≥ 50 |
| Laços quentes → bloco A | 50 | ≥ 50 |
| Laços quentes → bloco B (sinal de mV) | 94 | ≥ 50 |
| Laços quentes → coluna de medição | 240 | — |
| Entrada de 24 V (L9) → soquete mais próximo da matriz | 27 | — |
| RP2040 → soquete mais próximo da matriz | 65 | ≥ 50 (proposto) |
| Módulo OLED → soquete mais próximo da matriz | 61 | ≥ 50 (proposto) |
| T1 → soquete mais próximo da matriz | 59 | ≥ 40 (proposto) |

- **Bloco A no limite (50 mm).** Ele trabalha com sinais de volts (retificador). O bloco B, o único com entrada de milivolts, fica a 94 mm.
- **Entrada a 27 mm.** A zona de entrada só tem corrente contínua e o choque de modo comum, sem bordas rápidas. A regra 1 vale para os indutores, os diodos de roda livre e os capacitores de entrada dos conversores, e todos eles estão na zona dos laços quentes.

---

## 12. Pendências e decisões

| # | Item | Problema | Decisão / proposta | Situação | Afeta |
|---|---|---|---|---|---|
| FP1 | Dimensões da placa | 300 × 220 mm não comporta as zonas: ≈ 78.700 mm² contra 57.936 mm² úteis. A matriz 8 × 6 não resolve (seção 2) | **350 × 280 mm**, com a matriz 10 × 7. Custo estimado: PCB ≈ +R$ 100 (+48 % de área) e moldura ≈ +R$ 25, ou ≈ +R$ 125 por bancada (+4,8 %) (c). Tamanho confirmado no [stackup](stackup.md): a JLCPCB fabrica até 663 × 593 mm e monta SMT até 460 × 500 mm. Preço a cotar (ST3) | Pendente: muda §5.1 | §5.1, BOM, README, site, etapa 11 |
| FP2 | Posição da zona chaveada | O §5.1 pede o "canto oposto à matriz e ao DDS". No arranjo proposto, a zona chaveada fica no mesmo lado da cadeia do gerador, embora a 112 mm dela | Trocar por "canto traseiro esquerdo; laços quentes e indutores a ≥ 50 mm de qualquer soquete da matriz e da cadeia do gerador", no §5.1 e na regra 1 do orçamento de ruído | Pendente: muda §5.1 | §5.1, orçamento de ruído |
| FP3 | Tampa | A tampa transparente deixaria as DIPs à vista. OPA552, LDOs e LM317 passam de 45 °C e também precisam ficar fora do alcance | Tampa única em L sobre a zona chaveada, a fronteira, o estágio de saída e as DIPs; faixa opaca na face interna sobre as DIPs; altura ≥ 30 mm e fendas de ventilação | **Aplicado** (CLAUDE.md §5.2, mecânica) | Etapa 11 |
| FP4 | Chave POWER | SW1 interrompe até 1,42 A e por isso fica no canto do fundo, longe da mão do aluno | Avaliar SW1 comandando um interruptor de carga (ex.: MOSFET P depois de U1 + Q1) ou os pinos EN dos conversores. Com isso, SW1 pode ir para a IHM | Requisito | Etapa 1 |
| FP5 | Trilhos | — | +12 V, +5 V e V_aj no fundo; GND e −12 V na frente; trilho interno a um passo da linha de borda; +5 V e −12 V defasados de meio passo; ponta esquerda sem soquetes; TPs na ponta direita | Requisito | Etapa 8 |
| FP6 | Bloco A × OUT-ISO | Uma ligação fixa ao T1 carregaria o OUT-ISO com a ponte e os 470 µF, mesmo quando o aluno usa o J11 na matriz | O bloco A recebe o OUT-ISO por cabo, pelos soquetes de entrada do bloco | Requisito | Etapa 9 |
| FP7 | Apoio mecânico | Placa de 350 × 280 mm com 340 soquetes e a força de inserção dos plugues | 16 furos M3 (seção 9), 4 deles na matriz, com espaçadores até a base | Requisito | Etapas 8 e 11, mecânica |

---

## 13. Conclusão

- **A bancada não cabe em 300 × 220 mm.** A proposta é **350 × 280 mm** com a matriz 10 × 7 (FP1), ao custo estimado de ≈ R$ 125 por bancada.
- **Arranjo.** O gerador e as fontes ficam numa coluna à esquerda, a matriz na frente, a medição na borda direita e os blocos A–E no fundo. O sinal atravessa a bancada da esquerda para a direita, como no esquemático.
- **Regras de ruído.** Todas as distâncias da regra 1 fecham em ≥ 50 mm até a matriz e o gerador. A medição fica na região mais silenciosa da placa.
- **Tampa.** Uma só tampa cobre a zona chaveada, todos os pontos quentes e as DIPs, com faixa opaca sobre as DIPs (FP3, aplicado).
- **Próximo passo.** O [stackup](stackup.md) completou os itens da etapa 0. A porta de aceite espera a aprovação de FP1, FP2, ST1 e ST2.
