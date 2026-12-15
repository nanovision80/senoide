# Seleção de componentes — Senoide SND-01

Etapa 0 da [sequência de projeto](sequencia-de-projeto.md). Este documento define a política de compra dos componentes e registra a revisão de disponibilidade feita sobre as escolhas anteriores. A lista completa, com recomendável e substituto de cada item, está na [BOM](../bom/senoide-bom-estimada.xlsx), gerada por [`tools/gerar_bom.py`](../tools/gerar_bom.py).

---

## 1. Política de compra

1. **Disponibilidade primeiro.** Prefira peças fáceis de comprar no **AliExpress** e no **LCSC**. O LCSC também abastece a montagem SMT da JLCPCB, então uma peça disponível lá serve tanto ao protótipo montado à mão quanto ao lote montado em fábrica.
2. **Recomendável e substituto.** Cada item da BOM tem:
   - um **recomendável**, que é o componente da especificação, usado no projeto e no preço;
   - um **substituto**, para quando o recomendável faltar ou encarecer.
3. **Compatibilidade.** A BOM indica o que o substituto exige:

   | Compatibilidade | Significado |
   |---|---|
   | Pino a pino | Entra no mesmo footprint, sem mudar o esquemático |
   | Outro footprint | Mesma função; exige footprint alternativo na PCB (prever na etapa 11) |
   | Outro circuito | Exige mudança de esquemático (componentes ou topologia) |
   | Equivalente | Item genérico: qualquer peça que atenda à descrição |

4. **Peças críticas.** LT3045, LT3094, AD9833, AD5443 e OPA552 têm falsificações e remarcações no AliExpress. Compre esses componentes no LCSC ou em distribuidor autorizado. Se vierem do AliExpress, teste uma amostra do lote antes de montar.
5. **Compatibilidade estimada.** As compatibilidades e as marcas **(c)** foram avaliadas por datasheet e por experiência, mas nenhuma foi testada em bancada. Confirme cada uma no datasheet antes de fechar o footprint, na etapa do componente ou, no mais tardar, na etapa 11.

---

## 2. Revisão das escolhas anteriores

### 2.1 Trocas

| Ref. | Antes | Agora (recomendável) | Substituto | Motivo |
|---|---|---|---|---|
| F1 | Bourns MF-RX250 | Littelfuse **RXEF250** | MF-RX250 | Disponibilidade: o RXEF250 é bem mais comum no AliExpress. A especificação continua: 2,5 A e ≥ 60 V |
| U2, U3, U5 | TI LMR36015 | TI **TPS54360** | TPS54560 (pino a pino) | O LMR36015 **não tem entrada de sincronismo**, e a especificação pede conversores sincronizados e com fase intercalada. O TPS54360 sincroniza pelo pino RT/CLK (160 kHz–2,3 MHz) e é comum no AliExpress e no LCSC |
| U4 | TI TPS62933 | TI **TPS54360** | TPS54560 | O TPS62933 aceita no máximo **30 V** de entrada, mas a TVS grampeia em 38,9 V. O SOT-583 também é difícil de montar à mão. Com a troca, os 4 pré-reguladores usam o mesmo part number |
| D12–D15 | — | onsemi **MBRS3100T3G** | SS310 | Item novo: o TPS54360 não é síncrono e precisa de um diodo de roda livre. São 100 V porque o inversor chega a 54 V no surto |
| U8 | Diodes AP7361C-50 | ST **LDL1117S50R** | AMS1117-5.0 | O AP7361C aceita no máximo **6 V** de entrada, e o U4 entrega 6 V ±2 %, sem folga. O LDL1117 aceita até 18 V e tem a pinagem SOT-223 do AMS1117 |
| U10 | Diodes AP2112K-3.3 | ST **LDL1117S33R** | AMS1117-3.3 | Resolve a pendência P2 do [orçamento de potência](orcamento-de-potencia.md): em SOT-223, a TJ fica em ≈ 75 °C. Unifica a família com o U8 |
| U9 | TI TPS2596 | TI **TPS2553** | Silergy SY6280AAC | Disponibilidade: o TPS2553 é a chave de porta USB mais comum. Limite ajustável de 75 mA a 1,7 A e religamento automático. Use a versão sem "-1"; a "-1" trava desligada após a falha |
| C (bulk) | Polímero 100 µF / 25 V | Eletrolítico de alumínio 100 µF / 35 V | Genérico | O capacitor passa a amortecer o filtro π, e para isso precisa de ESR de 0,2–1 Ω, que o polímero não tem. Ver o [orçamento de ruído](orcamento-de-ruido.md), R1 |
| L5–L8 | — (só ferrite bead) | Bourns **SRR6028**, 4,7 µH | Sunlord SWPA6045 | Uma ferrite bead quase não atenua em 400 kHz, então o filtro π precisa de um indutor de verdade. As beads ficam para os picos acima de 10 MHz (R1) |
| L9 | — | Choque de modo comum ≥ 1 mH / ≥ 2 A | Toroidal genérico | Bloqueia a corrente de modo comum que o adaptador injeta na bancada (R3) |
| T1 | "Genérico (ex.: Block/Myrra)" | Enrolado sob encomenda, EI-30, 12 V : 12 V + 12 V | Toroidal sob encomenda | **Segurança.** Os transformadores comerciais pequenos têm primário de rede. Usado ao contrário, o enrolamento de 127/220 V ficaria com tensão perigosa dentro da bancada, o que fere o princípio de não ter tensão de rede na placa. Por isso, T1 tem só enrolamentos de baixa tensão. A tensão nominal de 12 V a 50 Hz deixa o núcleo em ≈ 74 % do fluxo nominal com 7,1 Vrms a 40 Hz. Enroladores locais fazem a peça a baixo custo |
| U24 | — | TI **LM4040A25** (2,5 V, 0,1 %) | TI REF3025 (0,2 %) | O calibrador de 1,000 Vpp ±0,5 % sai de um buffer lógico, cuja amplitude é a própria VCC. Com o +3,3 V de ±2 %, o requisito é impossível, então o buffer passa a ser alimentado pela referência |

### 2.2 Mantidos

| Ref. | Componente | Observação |
|---|---|---|
| D1 | SMBJ24A | Muito comum. Substituto: SMCJ24A (1500 W, SMC) |
| U1, Q1 | LM74700-Q1 + BSC028N06NS | Disponibilidade média. Substituto do conjunto: MOSFET P IRF5305S com zener de 12 V no gate (outro circuito) |
| U6, U7 | LT3045 / LT3094 | Disponíveis, inclusive em módulos de áudio, mas são peças críticas (seção 1, item 4). Substitutos: TPS7A4701 / TPS7A3301 com limitador de corrente externo, porque nenhum dos dois tem ILIM ajustável |
| U11 | LM317 | Muito comum. C_ADJ passa a ser obrigatório (orçamento de ruído, R4) |
| U13 | RP2040 | Muito comum. Substituto: módulo Raspberry Pi Pico soldado pelas bordas, que já traz flash e cristal |
| U16 | AD9833 | Muito comum, mas com falsificados. Substituto: AD9834 (TSSOP-20) |
| U17 | AD5443 | Substituto **pino a pino**: TI DAC7811 |
| U18 | MCP4822 | Comum. Substituto: MCP4922 (referência externa, SOIC-14) |
| U19, U20 | OPA2192 | Substituto pino a pino: LM4562, mais comum. Não é rail-to-rail e consome mais |
| U21 | OPA552 | Disponibilidade média; peça crítica. Substituto: BUF634A dentro do laço de U20 (outro circuito) |
| U22 | TLV3501 | Substituto: TLV3201 (40 ns, SOT-23-5), com bordas mais lentas |
| D2–D11 | PESD15VL1BA (16 pF) | Substituto: SD15C-01FTG, com capacitância maior; conferir o efeito nos canais de medição |

---

## 3. Efeito no custo

| | Antes | Depois |
|---|---:|---:|
| Linhas da BOM | 85 | 89 |
| Custo por bancada | R$ 2.553,40 | R$ 2.577,60 |
| Com contingência de 10 % | R$ 2.808,74 | R$ 2.835,36 |
| Lote de 20 com contingência | R$ 56.174,80 | R$ 56.707,20 |

Onde a diferença aparece:

- **Pré-reguladores e filtros π: +R$ 18,40.** Entram mais capacitores, os indutores do π e os diodos de roda livre; sai o polímero.
- **Choque de modo comum: +R$ 6,00.**
- **Referência do calibrador: +R$ 3,00.**
- **Troca do eFuse e dos LDOs: −R$ 3,20.**
