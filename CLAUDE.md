# CLAUDE.md — Senoide SND-01

Guia de contexto para agentes de IA e colaboradores que trabalham neste repositório.
Este arquivo é a **fonte única das especificações** do projeto. Se uma decisão de projeto mudar, atualize-a aqui primeiro e depois propague para o README, o website e os documentos em `hardware/`.

---

## 0. Regras do repositório (leia antes de qualquer commit)

1. **Autoria.** Todos os commits, tags e PRs são de autoria de `nanovision80 <2047212+nanovision80@users.noreply.github.com>`.
   - **Nunca** adicione `Co-Authored-By`, `Claude-Session`, "Generated with Claude Code" ou qualquer menção a assistentes de IA como contribuidores em mensagens de commit, tags, descrições de PR, changelogs ou arquivos do projeto.
   - Esta regra vale para este repositório e para todos os repositórios futuros do mesmo autor.
   - A configuração equivalente está em `.claude/settings.json`.
2. **Idioma.** Documentação, comentários, mensagens de commit e conteúdo didático em **português do Brasil**. Identificadores de código e part numbers ficam como no original.
3. **Commits.** Use mensagens curtas no imperativo, com prefixo de área:
   - `hw:`, `fw:`, `bom:`, `docs:`, `site:`, `aula:`, `guia:`, `ci:`, `chore:`.
   - Exemplo: `hw: define topologia do pré-regulador inversor`.
4. **Versões.** Use SemVer com tags anotadas `vMAJOR.MINOR.PATCH`.
   - `0.x` = projeto em desenvolvimento.
   - `1.0.0` = primeiro lote validado em sala.
5. **Status.** Ao concluir uma etapa da [sequência de projeto](#6-sequência-de-projeto-dos-componentes-eletrônicos), atualize a tabela de status no `README.md`, no `website/index.html` e na seção 10 deste arquivo.
6. **BOM.** A BOM é gerada por `tools/gerar_bom.py`. Para mudar itens ou preços, **edite o script e rode-o novamente**; não edite o `.xlsx` à mão, ou a próxima geração apaga a mudança.
7. **Website não é publicado automaticamente.** O site em `website/` é desenvolvido no repositório, e o autor decide depois onde publicá-lo. **Não** configure GitHub Pages, workflows de deploy ou qualquer outra hospedagem sem pedido explícito.
8. **Componentes.** Prefira peças fáceis de comprar no AliExpress e no LCSC (que abastece a montagem SMT da JLCPCB).
   - Cada item da BOM tem um **recomendável** (o da especificação) e um **substituto**, com a compatibilidade entre os dois.
   - Peças analógicas críticas (LT3045, LT3094, AD9833, AD5443, OPA552) têm falsificações no AliExpress: compre no LCSC ou em distribuidor, ou teste o lote.
   - Política completa: [`hardware/selecao-de-componentes.md`](hardware/selecao-de-componentes.md).

---

## 1. Visão geral

**Senoide SND-01** é uma bancada didática modular de **eletrônica analógica** para aulas práticas em cursos técnicos e de engenharia. O aluno:

- monta circuitos encaixando **portadores de componentes** numa matriz de soquetes de 2 mm (o circuito montado tem a forma do esquemático);
- alimenta o circuito com **fontes protegidas e de baixo ruído** e o excita com um **gerador de funções DDS** integrado;
- observa o resultado num **osciloscópio externo**, por BNCs e test points com terra próximo.

A bancada também traz **blocos fixos com inserção de falhas** (acionados pelo professor) para treinar diagnóstico.

Princípios de projeto:

1. **Segurança**: nenhuma tensão de rede na placa (alimentação SELV externa de 24 V DC) e todos os trilhos protegidos contra curto por tempo indeterminado.
2. **Medição limpa**: ripple < 1 mVpp nos trilhos analógicos, e o ruído da bancada nunca pode ser confundido com o fenômeno estudado.
3. **Correlação visual** entre esquema e hardware: serigrafia didática e portadores com símbolo.
4. **Robustez de sala de aula**: soquetes de 5.000 ciclos, ESD de ±8 kV nos conectores expostos, tampa protetora.
5. **Hardware aberto** (licença MIT), projetado em KiCad.

---

## 2. Estrutura do repositório

```
senoide/
├── CLAUDE.md                  ← este arquivo (especificação mestre)
├── README.md                  ← apresentação, status e badges
├── LICENSE                    ← MIT
├── assets/logo/               ← logo (senoide-logo.svg) e ícone (senoide-icon.svg)
├── bom/                       ← senoide-bom-estimada.xlsx (gerado)
├── tools/gerar_bom.py         ← gerador da BOM (fonte da verdade dos itens/preços)
├── tools/gerar_floorplan.py   ← gerador do floorplan (fonte da verdade da geometria das zonas)
├── tools/calcular_stackup.py  ← cálculos do stackup (impedância, corrente, espalhamento térmico)
├── hardware/
│   ├── sequencia-de-projeto.md← sequência detalhada, checklists e critérios de aceite
│   ├── orcamento-de-potencia.md, orcamento-de-ruido.md ← orçamentos da etapa 0
│   ├── planejamento-de-frequencias.md ← chaveamento, sincronismo, fases e harmônicas
│   ├── floorplan-preliminar.md (+ .svg) ← zonas da placa, distâncias, tampa e fixação
│   ├── stackup.md             ← stackup de 4 camadas, impedância, cobre e pedido
│   ├── selecao-de-componentes.md ← política de compra e revisão de disponibilidade
│   ├── placa-base/            ← projeto KiCad da placa principal (a criar na etapa 11)
│   ├── portadores/            ← projeto KiCad dos portadores de componentes
│   └── mecanica/              ← moldura, tampa, organizador (DXF/STEP)
├── firmware/                  ← firmware do RP2040 (gerador, display, calibrador)
├── planos-de-aula/            ← planos de aula (PA-xx) para o professor
├── guias-de-laboratorio/      ← guias de laboratório (GL-xx) para o aluno
└── website/                   ← site do projeto em desenvolvimento (visão geral, manuais, experimentos); hospedagem a definir
```

### Convenções de nomes

| Tipo | Padrão | Exemplo |
|---|---|---|
| Plano de aula | `planos-de-aula/PA-NN-titulo-curto.md` | `PA-01-instrumentacao-e-ponta-de-prova.md` |
| Guia de laboratório | `guias-de-laboratorio/GL-NN-titulo-curto.md` | `GL-01-instrumentacao-e-ponta-de-prova.md` |
| Correspondência | `PA-NN` ↔ `GL-NN` ↔ experimento nº NN da seção 9 | — |
| Designadores | J (conector), U (CI), Q, D, R, C, L, F, SW, TP (sinal), TPG (terra), RV (potenciômetro), JP (jumper) | `TP12`, `TPG3` |
| Arquivos | minúsculas, hífens, sem acentos | `fonte-ajustavel.kicad_sch` |

---

## 3. Arquitetura

```
Adaptador 24 V DC (SELV, externo)
   │
[Proteção de entrada] PTC 2,5 A / ≥ 60 V · TVS SMBJ24A · choque de modo comum · diodo ideal LM74700 + MOSFET · chave liga/desliga
   │ 24 V          U2–U5: TPS54360 (60 V), sincronizados em 400 kHz por X2 (4 MHz) + 74HC4017
   ├─► Buck U2 ───────── +15,5 V ─► filtro π ─► LDO LT3045 ─► +12 V (400 mA)
   ├─► Inversor U3 ───── −15,5 V ─► filtro π ─► LDO LT3094 ─► −12 V (400 mA)
   ├─► Buck U4 ────────── +6 V ──► filtro π ─► LDO LDL1117 ─► limitador TPS2553 ─► +5 V (600 mA)
   │                       └─► ferrite ─► LDO LDL1117 ─► +3,3 V (MCU)
   └─► Buck rastreador U5 (Vout+2,5 V) ─► filtro π ─► LM317 + limitação ─► 0–15 V (0–200 mA)
             ±15,5 V (filtrado) ─► estágio de saída do gerador (OPA552)

RP2040 ─ SPI ─► AD9833 ─► filtro elíptico 7ª ordem ─► MDAC AD5443 (amplitude)
                                                     ─► somador de offset (MCP4822) ─► OPA552
                                                     ─► OUT 50 Ω (BNC) · OUT-PWR 0 Ω (2 mm) · SYNC (BNC)
                                                        OUT-PWR ─► T1 (isolação 1:1+1) ─► OUT-ISO (A, CT, B)
RP2040 ─► OLED 1,3" · encoder · 3 teclas · USB-C · SWD · calibrador 1 kHz · ADC (V/I da fonte ajustável)

Matriz 10×7 nós (2 mm) + trilhos ±12 V, +5 V, GND, V_aj · 4 BNC de medição (roteáveis) · 40 TP + 20 TPG
Blocos fixos A–E com chaves DIP de falha sob a tampa
```

---

## 4. Especificações elétricas

### 4.1 Entrada de energia

| Parâmetro | Valor |
|---|---|
| Entrada | 24 V DC ±10 %, adaptador externo certificado SELV (ex.: Mean Well GST36B24) |
| Corrente máxima de entrada | 1,42 A no pior caso com 21,6 V (ver [orçamento de potência](hardware/orcamento-de-potencia.md)) |
| Proteção | PTC rearmável ≥ 60 V / Ihold 2,5 A (RXEF250), TVS 24 V / 600 W (SMBJ24A), choque de modo comum ≥ 1 mH, diodo ideal contra inversão (LM74700 + MOSFET N) |
| Conector | DC jack 5,5 × 2,1 mm (centro positivo) |

### 4.2 Trilhos de alimentação

| Trilho | Tensão | Corrente | Proteção | Topologia | Ruído-alvo |
|---|---|---|---|---|---|
| +12 V | +12,0 V ±1 % | 300 mA (ILIM 400 mA) | ILIM + PGOOD → LED | Buck → filtro π → LT3045 | < 1 mVpp (BW 20 MHz) |
| −12 V | −12,0 V ±1 % | 300 mA (ILIM 400 mA) | ILIM + PGOOD → LED | Inversor → filtro π → LT3094 | < 1 mVpp |
| +5 V | +5,0 V ±2 % | 500 mA (limite 600 mA) | Chave limitadora TPS2553 | Buck 6 V → filtro π → LDO | < 5 mVpp |
| +3,3 V | interno (MCU) | — | — | LDO | — |
| V_aj | 0–15 V | 0–200 mA, limite ajustável | Limitação de corrente | Buck rastreador → filtro π → LM317 | < 2 mVpp |

Requisitos adicionais:

- **Curto-circuito** de qualquer trilho ao GND por tempo indeterminado, sem dano. O LED do trilho indica a sobrecarga.
- **Sequenciamento**: ±12 V sobem juntos (soft-start comum), para evitar latch-up de amp-ops do aluno.
- **Pré-reguladores** sincronizados na mesma frequência (≈ 400 kHz, spread-spectrum desativado para não modular o ruído na faixa de áudio), com fase intercalada.
  - Os quatro são TPS54360. Com indutores de 33 µH, U2 e U3 ficam em PWM fixo mesmo em vazio, fora do Eco-mode.
  - O relógio de sincronismo é próprio e não depende do firmware: oscilador de 4 MHz + contador 74HC4017, com U2 e U3 em oposição de fase ([planejamento de frequências](hardware/planejamento-de-frequencias.md)).
- **Ruído por ponto da cadeia** ([orçamento de ruído](hardware/orcamento-de-ruido.md)): ≤ 20 mVpp na saída de cada conversor e ≤ 0,2 mVpp na entrada de cada LDO, depois do filtro π.
- **Leitura de V e I da fonte ajustável** no display, pelo ADC do RP2040 + INA180.

### 4.3 Gerador de funções

| Parâmetro | Valor |
|---|---|
| Formas de onda | Senoidal, triangular, quadrada, pulso (duty 1–99 %) |
| Frequência | 0,1 Hz – 1 MHz, resolução de 0,1 Hz |
| Amplitude | 0–20 Vpp até 100 kHz; 0–5 Vpp até 1 MHz (em carga de alta impedância) |
| Offset DC | ±10 V, resolução de 10 mV; o firmware limita a soma do módulo do offset com a tensão de pico a 12,5 V (excursão do OPA552 com ±15,5 V) |
| Distorção (senoidal) | THD < 0,5 % até 100 kHz |
| Saídas | OUT (BNC, 50 Ω ou 0 Ω por jumper), OUT-PWR (2 mm, 0 Ω, até 200 mA), OUT-ISO (2 mm: A, CT, B — secundário isolado do transformador T1), SYNC (BNC, TTL 3,3 V) |
| Proteção da saída | Limitação de corrente do OPA552 + proteção térmica; suporta curto contínuo |
| Interface | OLED 1,3" 128×64, encoder rotativo com chave, 3 teclas (forma, faixa, saída on/off) |
| Funções extras | Varredura linear/log de frequência (para Bode no osciloscópio), modo "dica" com sugestão de V/div e s/div |

**OUT-ISO.** A saída do gerador é referenciada ao GND. Uma ponte retificadora ou um retificador de onda completa com derivação central exigem fonte **flutuante**; sem ela, um diodo da ponte fica em curto. Por isso, o OUT-PWR aciona o transformador de isolação **T1** (1:1+1, derivação central, 2 VA, 50/60 Hz), cujo secundário sai em 3 soquetes (A, CT, B). T1 tem só enrolamentos de baixa tensão e é enrolado sob encomenda: um transformador de rede ligado ao contrário deixaria tensão perigosa no enrolamento de 127/220 V. Com ±10 V de pico no primário, o núcleo trabalha abaixo do fluxo nominal. Use o OUT-ISO apenas entre 40 Hz e 400 Hz.

Conta de dimensionamento do estágio de saída: com 20 Vpp a 100 kHz, SR = 2π·f·Vp = 2π·100 kHz·10 V ≈ 6,3 V/µs. O OPA552 (24 V/µs) dá folga de cerca de 4×.

### 4.4 Medição

- **4 BNC (CH1–CH4)**, roteáveis por jumpers para qualquer nó da matriz ou bloco fixo.
- **40 test points de sinal (TP)** em laço e **20 test points de terra (TPG)** a ≤ 5 mm de um TP, para usar a mola de terra da ponta.
- **Calibrador**: onda quadrada de 1 kHz e 1,000 Vpp ±0,5 % (buffer alimentado por referência de 2,5 V / 0,1 % + divisor 0,1 %), para compensar a ponta ×10.
- **ESD**: diodos PESD15VL1BA em todos os BNCs e soquetes de sinal expostos; ±8 kV contato (IEC 61000-4-2).

### 4.5 Matriz de montagem

- 10 × 7 nós; cada nó com **4 soquetes de 2 mm** interligados; passo de **19,05 mm** (0,75").
- Trilhos de borda com soquetes isolados coloridos:

  | Trilho | Cor |
  |---|---|
  | +12 V | vermelho |
  | −12 V | azul |
  | +5 V | laranja |
  | GND | preto |
  | V_aj | amarelo |

- Cada nó tem um TP ou acesso direto por pino de ponta.
- Os nós de borda trazem serigrafia de coordenadas (A1…J7), para os guias indicarem posições.

### 4.6 Portadores de componentes

| Tipo | Dimensão | Pinos | Conteúdo |
|---|---|---|---|
| Simples (2 terminais) | 19 × 38 mm | 2 pinos de 2 mm, passo 19,05 mm | 1 componente, símbolo e valor serigrafados, capa de acrílico |
| Transistor | 38 × 38 mm | 3 pinos (B, C, E marcados) | 1 transistor |
| CI DIP-8 | 38 × 38 mm | 4–8 pinos | soquete torneado + 2× 100 nF de desacoplamento já montados |
| Ponte | 19 × 38 mm | 2 | curto (jumper) |

### 4.7 Blocos fixos com inserção de falhas

As falhas são acionadas por chaves DIP **sob a tampa de acrílico**, que só abre com a chave Allen do professor.

| Bloco | Circuito | Falhas (posições da DIP) |
|---|---|---|
| A | Retificador em ponte + filtro capacitivo (alimentado pelo OUT-ISO) | 1: diodo aberto (vira meia onda) · 2: capacitor seco (ESR alto em série) |
| B | Amplificador BJT emissor comum | 1: C_E aberto · 2: R_B2 aberto (saturação) · 3: capacitor de acoplamento em curto |
| C | Amp-op inversor/não inversor | 1: realimentação aberta · 2: −V ausente (ceifamento assimétrico) |
| D | Oscilador ponte de Wien | 1: controle de ganho desativado (distorção) |
| E | Regulador série zener + transistor | 1: zener aberto · 2: transistor com fuga |

---

## 5. Projeto físico

### 5.1 PCB principal

| Item | Especificação |
|---|---|
| Dimensões | ≈ 300 × 220 mm |
| Camadas | 4: L1 sinal / L2 GND contínuo / L3 alimentação / L4 sinal |
| Stackup | JLC04161H-3313 (JLCPCB): pré-impregnado de 0,1 mm entre L1–L2 e L3–L4, núcleo de 1,265 mm; L3 em GND com ilhas de alimentação ([stackup](hardware/stackup.md)) |
| Material | FR-4 Tg 170, 1,6 mm; cobre 1 oz externo, 2 oz interno |
| Acabamento | ENIG |
| Terra | Plano único, sem divisão AGND/DGND; disciplina por zonas no floorplan |
| Zona chaveada | Canto oposto à matriz e ao DDS; loops de corrente quente mínimos; via-stitching de borda |
| Saída do gerador | Microstrip de 50 Ω com guarda de vias |
| Serigrafia | Esquemáticos dos blocos fixos impressos ao lado do circuito real |
| Testabilidade | Pads de teste ICT na face inferior, SWD, TPs de cada trilho |

### 5.2 Mecânica

- Moldura de alumínio anodizado, pés de borracha.
- Tampa de acrílico de 3 mm, numa só peça, sobre a área chaveada, os pontos quentes (LDOs, LM317, OPA552) e as DIPs de falha, com faixa opaca sobre as DIPs ([floorplan](hardware/floorplan-preliminar.md#8-térmica-e-tampa)).
- Organizador com espuma recortada para o kit de portadores e cabos.

### 5.3 Firmware (RP2040)

- C/C++ com Pico SDK.
- Tarefas:
  - controle do AD9833, do MDAC e do DAC de offset, limitando a soma do módulo do offset com a tensão de pico a 12,5 V;
  - varredura de frequência;
  - interface (OLED + encoder);
  - calibrador de 1 kHz por PWM;
  - leitura de V/I da fonte ajustável;
  - modo "dica";
  - console serial USB para atualização e scripts de aula.
- Calibração de fábrica (ganho/offset do gerador) gravada na flash.

---

## 6. Sequência de projeto dos componentes eletrônicos

A ordem segue **dependências físicas e de risco**: primeiro o que alimenta e protege, depois o que gera e mede, por fim o que o aluno toca. Cada etapa tem uma **porta de aceite**; só se avança quando ela é cumprida. Os checklists detalhados ficam em [`hardware/sequencia-de-projeto.md`](hardware/sequencia-de-projeto.md).

| # | Etapa | Componentes principais | Porta de aceite |
|---|---|---|---|
| 0 | Requisitos e arquitetura | — | Orçamento de potência, orçamento de ruído e floorplan preliminar revisados |
| 1 | Entrada de energia e proteção | J1, F1, D1, L9, U1, Q1, SW1 | Inversão de polaridade e surto de 36 V sem dano (simulação + bancada) |
| 2 | Pré-reguladores chaveados | U2–U5 (TPS54360), D12–D15, L1–L8, filtros π, X2 + U25 (sincronismo) | Eficiência > 85 %; ripple ≤ 20 mVpp na saída do conversor e ≤ 0,2 mVpp na entrada do LDO; temperatura < 60 °C |
| 3 | Pós-reguladores lineares e proteções | U6–U10, LEDs de status | Ripple < 1 mVpp; curto contínuo sem dano; sequenciamento ±12 V |
| 4 | Fonte ajustável | U5, U11, Q2/Q7, U12, RV1/RV2 | 0–15 V; limite 0–200 mA; dissipação no LM317 < 1 W em qualquer ponto |
| 5 | Núcleo digital | U13–U15, Y1, DISP1, ENC1, J2, J3 | Boot USB, SWD, display e encoder funcionando |
| 6 | Gerador DDS | U16–U22, X1, filtro de reconstrução, J4–J6, T1, J11 | Faixa, amplitude, offset e THD conforme 4.3; curto na saída sem dano |
| 7 | Rede de medição | J7–J10, TP/TPG, D2–D11, U23, U24 | Calibrador 1,000 Vpp ±0,5 %; ESD ±8 kV |
| 8 | Matriz de montagem | Soquetes de nós e trilhos | Resistência de contato < 10 mΩ; continuidade de todos os nós |
| 9 | Blocos fixos A–E | Circuitos + DIPs | Cada falha produz a assinatura esperada no osciloscópio |
| 10 | Portadores | PCBs de portador, pinos | Encaixe/retirada sem ferramenta; 5.000 ciclos |
| 11 | Integração e layout | Floorplan, stackup, DRC/DFM, 3D | DRC limpo, revisão de layout por par, BOM congelada |
| 12 | Protótipo e bring-up | Ordem: 1 → 2 → 3 → 4 → 5 → 6 → 7 → 8 → 9 | Todos os ensaios da seção 8 aprovados |
| 13 | Firmware completo | — | Todas as funções de 5.3 |
| 14 | Piloto pedagógico | 2 turmas | Montagem média < 10 min por experimento; questionário de satisfação |

---

## 7. Lista de materiais (BOM estimada)

- **Arquivo**: [`bom/senoide-bom-estimada.xlsx`](bom/senoide-bom-estimada.xlsx).
  - Abas: **Resumo** (custo por subsistema, total por bancada e por lote), **BOM** (91 linhas), **Portadores** (kit de 70 portadores) e **Premissas** (lote, contingência, custos-base, legenda de compatibilidade).
  - Cada item tem **recomendável** (fabricante e PN da especificação), **substituto** e **compatibilidade** (pino a pino, outro footprint, outro circuito, equivalente). O preço é o do recomendável.
- **Política de compra e revisão de disponibilidade**: [`hardware/selecao-de-componentes.md`](hardware/selecao-de-componentes.md).
- **Gerador**: `python3 tools/gerar_bom.py`. Requer `openpyxl`; os totais são fórmulas.
- **Base de preços**: estimativas em R$, dez/2026, lote de 20 unidades. **Nenhum item foi cotado ainda**; todos os itens estão com status "Estimado".

Resumo (gerado pela planilha):

| Subsistema | Custo/bancada (R$) |
|---|---:|
| 01 Entrada de energia | 35,00 |
| 02 Pré-reguladores chaveados | 125,70 |
| 03 Pós-reguladores lineares | 111,10 |
| 04 Fonte ajustável | 28,90 |
| 05 Núcleo digital | 56,40 |
| 06 Gerador DDS | 265,00 |
| 07 Medição e proteção | 146,80 |
| 08 Matriz de montagem | 360,00 |
| 09 Blocos fixos com falhas | 46,50 |
| 10 Passivos gerais | 28,40 |
| 11 Fabricação e montagem | 500,00 |
| 12 Portadores de componentes | 299,30 |
| 13 Acessórios e cabos | 317,00 |
| 14 Mecânica | 264,00 |
| **Total por bancada** | **2.584,10** |
| **Com contingência de 10 %** | **2.842,51** |
| **Lote de 20 com contingência** | **56.850,20** |

> A proposta inicial estimava ≈ R$ 1.700 por bancada. O detalhamento da BOM elevou o valor, sobretudo por causa dos 340 soquetes de 2 mm da matriz, da fabricação e montagem da PCB grande e dos acessórios.
>
> Alavancas de redução já mapeadas:
> - matriz 8×6 em vez de 10×7;
> - soquetes nacionais;
> - montagem THT própria;
> - cabos produzidos internamente.

### Kit de portadores (por bancada, 70 peças)

| Grupo | Itens |
|---|---|
| Resistores | Série E3, 100 Ω a 1 MΩ: 100, 220, 470 Ω; 1; 2,2; 4,7; 10; 22; 47; 100; 220; 470 kΩ; 1 MΩ. 2 de cada (26 peças) |
| Potenciômetros | 10 kΩ linear (2) |
| Capacitores | 1 nF, 10 nF, 100 nF, 1 µF, 10 µF, 100 µF; 2 de cada (12) |
| Indutores | 1 mH, 10 mH (2) |
| Diodos | 1N4148 (4), 1N4007 (4), zener 5,1 V e 9,1 V (2) |
| Transistores | BC547 (2), BC557 (2), BD139 (1) |
| LEDs | vermelho, verde (2) |
| CIs | TL072 (2), LM358, NE555, LM317 (5) |
| Pontes | jumper (6) |
| Cabos | 30 cabos de 2 mm empilháveis + 4 BNC–2 mm + 1 BNC–BNC |

---

## 8. Plano de validação

| Ensaio | Critério |
|---|---|
| Ruído dos trilhos ±12 V | < 1 mVpp, BW 20 MHz, ponta ×1 com mola de terra; piso do osciloscópio ≤ 0,3 mVpp, medido no mesmo ponto ([método](hardware/orcamento-de-ruido.md#10-método-de-medição)) |
| Curto em cada trilho | Indefinido, sem dano, LED de sobrecarga aceso, recuperação automática |
| Inversão de polaridade de entrada | Sem dano |
| Gerador | Faixa, amplitude, offset e THD conforme 4.3 |
| Calibrador | 1,000 Vpp ±0,5 %, 1 kHz ±0,1 % |
| ESD | ±8 kV contato nos BNCs e soquetes de sinal (IEC 61000-4-2) |
| Durabilidade | 5.000 ciclos de inserção nos soquetes de 2 mm |
| Térmico | 2 h a plena carga em todos os trilhos, a 35 °C ambiente; nenhuma superfície acessível > 45 °C |
| Pedagógico | Montagem média < 10 min por experimento (protoboard de referência: > 25 min) |

---

## 9. Catálogo de experimentos (base dos PA/GL)

| Nº | Experimento | Observação no osciloscópio |
|---|---|---|
| 01 | Instrumentação: compensação da ponta ×10 | Quadrada com sobressinal/arredondada → ajuste |
| 02 | RC: carga e descarga | Exponencial; τ por cursores |
| 03 | Filtros RC passa-baixa e passa-alta | Atenuação e defasagem; Lissajous (XY) |
| 04 | Ressonância RLC série/paralelo | Pico de amplitude; fator Q |
| 05 | Retificadores meia onda, onda completa, ponte | Ripple × carga × capacitor |
| 06 | Ceifadores e grampeadores | Corte e deslocamento DC |
| 07 | Curva característica do diodo | Curva I×V em XY |
| 08 | BJT emissor comum: polarização e ganho | Ganho, defasagem de 180°, ceifamento |
| 09 | Transistor como chave | Tempos de subida/descida, saturação |
| 10 | Amp-op inversor, não inversor, seguidor | Ganho, fase, slew rate |
| 11 | Integrador e diferenciador | Quadrada ↔ triangular |
| 12 | Comparador e Schmitt trigger | Histerese em XY |
| 13 | Filtro ativo Sallen-Key | Bode por varredura |
| 14 | Oscilador ponte de Wien | Senoide autossustentada; Barkhausen |
| 15 | 555 astável e monoestável | Duty, período, pinos 2/3/6 |
| 16 | Regulador de tensão | Regulação de linha/carga, ripple |
| 17 | Amplificador diferencial | CMRR |
| 18 | Diagnóstico de falhas (blocos A–E) | Assinatura da falha |

---

## 10. Status atual

| Item | Situação |
|---|---|
| Versão | v0.1.0, especificação inicial |
| Etapa | 0, Requisitos e arquitetura |
| Concluído | Especificação, BOM estimada, sequência de projeto, estrutura de documentação, website, modelos de PA/GL, PA-01/GL-01, orçamento de potência, revisão de disponibilidade dos componentes, orçamento de ruído, planejamento de frequências, floorplan preliminar (proposto; FP1 e FP2 aguardam aprovação), stackup de 4 camadas (proposto; ST1 e ST2 aguardam aprovação) |
| Próximo | Porta de aceite da etapa 0: aprovar FP1, FP2, ST1 e ST2 e cotar a placa (ST3); depois, tag `v0.2.0` e etapa 1 (esquemático de entrada) |

---

## 11. Como trabalhar neste repositório

- **Novo plano de aula**: copie `planos-de-aula/_modelo-plano-de-aula.md` para `PA-NN-....md` e atualize o índice em `planos-de-aula/README.md`.
- **Novo guia**: copie `guias-de-laboratorio/_modelo-guia-de-laboratorio.md` para `GL-NN-....md` e atualize o índice em `guias-de-laboratorio/README.md`.
- **Mudou a BOM?** Edite `tools/gerar_bom.py`, rode-o e atualize o resumo da seção 7 com os novos totais da aba Resumo.
- **Mudou o floorplan?** Edite `tools/gerar_floorplan.py`, rode-o e atualize as seções 2, 3 e 11 de `hardware/floorplan-preliminar.md` com as áreas e distâncias que ele imprime.
- **Mudou o stackup?** Edite `tools/calcular_stackup.py`, rode-o e atualize as tabelas das seções 3 e 7 de `hardware/stackup.md`.
- **Website**: HTML/CSS puros em `website/`, sem build. Mantenha-o portátil: caminhos relativos entre as páginas e nenhuma dependência de um serviço de hospedagem específico.
- **Visualizar o site localmente**: `python3 -m http.server -d website 8000`.
