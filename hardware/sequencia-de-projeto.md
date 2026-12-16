# Sequência de projeto dos componentes eletrônicos — Senoide SND-01

Este documento detalha **em que ordem** cada subsistema é projetado, **por quê** e **como se decide que ele está pronto**. A especificação normativa (valores-alvo) está no [`CLAUDE.md`](../CLAUDE.md); aqui ficam o raciocínio, os checklists e os critérios de aceite.

## Lógica da ordem

```
 0 Requisitos ─► 1 Entrada ─► 2 Pré-reg. ─► 3 LDOs ─► 4 Fonte aj.
                                              │
                                              ├─► 5 Digital ─► 6 Gerador DDS ─► 7 Medição
                                              │
                                              └─► 8 Matriz ─► 9 Blocos A–E ─► 10 Portadores
                                                                     │
                                  11 Integração/layout ◄─────────────┘
                                         │
                                  12 Protótipo/bring-up ─► 13 Firmware ─► 14 Piloto
```

1. **Energia primeiro.** Todo circuito depende dos trilhos, e o ruído e a proteção definem o que é possível medir depois.
2. **Do mais arriscado ao menos arriscado.** O conversor inversor e o estágio de saída do gerador concentram o risco de EMI e de estabilidade, por isso são resolvidos cedo.
3. **O que o aluno toca vem por último**, porque herda restrições (correntes, proteções, pinagem) das etapas anteriores.
4. **O bring-up repete a ordem do projeto**, então uma falha na placa aponta para uma única etapa.

---

## Etapa 0: Requisitos e arquitetura

- [x] Orçamento de potência por trilho (pior caso: todos os trilhos no limite + gerador a 200 mA): [`orcamento-de-potencia.md`](orcamento-de-potencia.md).
- [x] Revisão de disponibilidade dos componentes (AliExpress/LCSC), com recomendável e substituto na BOM: [`selecao-de-componentes.md`](selecao-de-componentes.md).
- [x] Orçamento de ruído: ripple admissível em cada ponto da cadeia (pré-reg. → filtro π → LDO): [`orcamento-de-ruido.md`](orcamento-de-ruido.md).
- [x] Planejamento de frequências: chaveamento em 400 kHz, relógio de sincronismo, fases e harmônicas versus filtro de reconstrução: [`planejamento-de-frequencias.md`](planejamento-de-frequencias.md).
- [x] Floorplan preliminar: zona chaveada × zona analógica × matriz, com as regras da seção 9 do orçamento de ruído: [`floorplan-preliminar.md`](floorplan-preliminar.md) (FP1 e FP2 aguardam aprovação).
- [x] Definição do stackup de 4 camadas com o fabricante (impedância de 50 Ω): [`stackup.md`](stackup.md) (ST1 e ST2 aguardam aprovação).

**Porta de aceite:** documentos de orçamento revisados; floorplan e stackup aprovados.

## Etapa 1: Entrada de energia e proteção

Componentes: J1, F1 (PTC RXEF250, 2,5 A / ≥ 60 V), D1 (SMBJ24A), L9 (choque de modo comum), U1 (LM74700) + Q1, SW1, LED1.

- [ ] Dimensionar o PTC para a corrente de pico de partida (inrush dos capacitores de entrada).
- [ ] Verificar que a TVS grampeia abaixo do máximo absoluto dos buck (60 V), contando os 15,5 V somados na chave do inversor U3, e acima de 26,4 V (24 V + 10 %).
- [ ] SMBJ24A: medir a corrente de fuga com 26,4 V (acima do VRWM de 24 V, abaixo do VBR mínimo de 26,7 V).
- [ ] Definir a forma do surto de 36 V do ensaio. Um surto longo faz a TVS conduzir até o PTC desarmar; verificar a energia na TVS e o tempo de desarme do PTC.
- [ ] Simular a inversão de polaridade e a conexão "a quente" do adaptador.
- [ ] Choque de modo comum L9 (≥ 1 mH, ≥ 2 A) junto ao J1: verificar a queda DC e a ressonância com os capacitores de entrada.
- [ ] Avaliar SW1 comandando um interruptor de carga ou os EN dos conversores, em vez de interromper 1,42 A, para levá-lo à IHM (floorplan, FP4).

**Porta de aceite:** inversão de polaridade e surto de 36 V sem dano, em simulação e em bancada.

## Etapa 2: Pré-reguladores chaveados

Componentes: U2 (buck +15,5 V), U3 (inversor −15,5 V), U4 (buck +6 V) e U5 (buck rastreador), todos TPS54360; D12–D15 (roda livre); L1–L4 (33 µH); filtros π (L5–L8, C_d); X2 (4 MHz) + U25 (74HC4017), relógio de sincronismo.

- [ ] Confirmar indutores e capacitores (33 µH; 6 × 10 µF na saída do inversor) com a capacitância efetiva sob polarização.
- [ ] Inversor: verificar que a tensão na chave (Vin + |Vout| ≈ 40 V) e a corrente de pico ficam dentro dos limites.
- [ ] Sincronizar os conversores pelo RT/CLK (RT = 243 kΩ) com o relógio de X2/U25: pulsos de 10 %, fases 0°/180°/72°/252° para U2/U3/U4/U5, acoplados por 10 pF C0G (no inversor, o GND do CI fica em −15,5 V).
- [ ] Medir no pino RT/CLK: cruzar 0,5 V e 2,0 V sem sair de −0,3 V a 3,6 V; montar o grampo BAT54 só se o mínimo passar de −0,3 V.
- [ ] Malhas: cruzamento ≤ 40 kHz nos bucks e ≤ 20 kHz no inversor (zero no semiplano direito ≈ 100 kHz); realimentação tirada antes do filtro π.
- [ ] Filtro π pós-chaveado: atenuação ≥ 40 dB em 400 kHz (4,7 µH + 2 × 10 µF) e ressonância amortecida por eletrolítico de alumínio (pico ≤ 4 dB).
- [ ] Medir o limiar do Eco-mode de U2 e U3 em vazio (devem ficar em PWM fixo); plano B: pré-carga ou LM76003.
- [ ] Malha do buck rastreador: Vout = V_aj + 2,5 V, com resposta mais lenta que a do LM317.

**Porta de aceite:** eficiência > 85 %; ripple ≤ 20 mVpp na saída de cada conversor e ≤ 0,2 mVpp na entrada de cada LDO; temperatura < 60 °C a plena carga.

## Etapa 3: Pós-reguladores lineares e proteções

Componentes: U6 (LT3045), U7 (LT3094), U8 (LDL1117, +5 V), U9 (TPS2553, limitador do +5 V), U10 (LDL1117, +3,3 V), LED2–LED5, Q3–Q6.

- [ ] Ajustar ILIM para 400 mA e usar PGOOD para o LED de sobrecarga.
- [ ] Soft-start comum para ±12 V (sequenciamento simétrico).
- [ ] Verificar a dissipação (3,5 V × 0,3 A ≈ 1 W por LDO) e a área de cobre térmica.
- [ ] Vias no pad térmico dos DFN: cobertas na face inferior ou preenchidas e tampadas (stackup, ST4).

**Porta de aceite:** ripple < 1 mVpp (BW 20 MHz); curto contínuo sem dano; ±12 V sobem simultaneamente (±1 ms).

## Etapa 4: Fonte ajustável

Componentes: U11 (LM317), Q2/Q7 (limitação), U12 (INA180), RV1/RV2, HS1.

- [ ] Limitação de corrente ajustável de 0 a 200 mA.
- [ ] Leitura de V e I pelo ADC do RP2040 (divisor + INA180).
- [ ] Verificar a dissipação no pior caso com o rastreador.
- [ ] C_ADJ de 10 µF no LM317 + diodo de descarga; o limitador de corrente precisa atuar com C_ADJ presente (R4 do orçamento de ruído).

**Porta de aceite:** 0–15 V, limite de 0–200 mA, dissipação no LM317 < 1 W em qualquer ponto de operação.

## Etapa 5: Núcleo digital

Componentes: U13 (RP2040), U14 (flash), Y1, DISP1, ENC1, SW2–SW4, J2 (USB-C) + U15, J3 (SWD).

- [ ] Seguir o design de referência do RP2040 (desacoplamento, cristal, flash).
- [ ] Barramentos: SPI para AD9833/AD5443/MCP4822, I²C para o OLED, ADC para V/I.
- [ ] SPI com SCLK ≤ 5 MHz e 33 Ω em série junto ao RP2040; o display só é atualizado quando o conteúdo muda (planejamento de frequências, F7).
- [ ] Isolar o retorno digital da zona analógica pelo floorplan (o plano de terra é único).

**Porta de aceite:** boot por USB, gravação por SWD, display e encoder funcionando.

## Etapa 6: Gerador DDS

Componentes: U16 (AD9833), X1, filtro elíptico de 7ª ordem, U17 (AD5443), U18 (MCP4822), U19/U20 (OPA2192), U21 (OPA552), U22 (TLV3501), J4–J6, T1 (transformador de isolação do OUT-ISO), J11.

- [ ] Filtro de reconstrução com fc ≈ 2 MHz e atenuação > 60 dB em 25 MHz − 1 MHz.
- [ ] Controle de amplitude pelo MDAC (0–100 %, 12 bits).
- [ ] Offset somado antes do estágio de potência (±10 V), com o firmware limitando a soma do módulo do offset com a tensão de pico a 12,5 V.
- [ ] Estabilidade do OPA552 com carga capacitiva (cabo): resistor de isolação e rede de compensação.
- [ ] Dissipação do OPA552 (P6): dissipador ou área de cobre, porque o cobre interno mais grosso só ganha ≈ 5 °C (stackup, §7.1); vias no pad térmico conforme a ST4.
- [ ] Onda quadrada pelo comparador (tempo de subida < 20 ns) e SYNC.
- [ ] Triangular × filtro elíptico: desviar para um RC simples ou limitar a 200 kHz (F4 do planejamento de frequências).
- [ ] Quadrada e pulso pelo comparador sobre a triangular; duty de 1 % só até ≈ 100 kHz (F5).
- [ ] Informar no manual o tempo de subida da OUT (≈ 0,8 · Vpp / 24 V/µs); o exp. 09 usa o SYNC (F6).
- [ ] Avaliar o atenuador de −20 dB na saída para amplitudes < 2 Vpp (R6 do orçamento de ruído).
- [ ] OUT-ISO: especificar T1 (2 VA, 1:1+1, só baixa tensão, enrolado sob encomenda: 12 V : 12 V + 12 V); verificar a saturação do núcleo em 40 Hz com ±10 V de pico e a corrente de magnetização frente ao limite do OPA552; impedir offset DC no primário (capacitor de bloqueio ou offset forçado a 0 V quando o OUT-ISO estiver em uso).

**Porta de aceite:** faixa, amplitude, offset e THD conforme a seção 4.3 do CLAUDE.md; curto na saída sem dano.

## Etapa 7: Rede de medição

Componentes: J7–J10, TP1–TP40, TPG1–TPG20, D2–D11, U23, U24 (referência de 2,5 V), divisor de precisão.

- [ ] Cada TP com um TPG a ≤ 5 mm.
- [ ] Roteamento dos BNCs por jumpers com o mínimo de comprimento de trilha.
- [ ] Calibrador: 1 kHz por PWM, buffer alimentado pela referência U24 (2,5 V, 0,1 %) e divisor de 0,1 % para 1,000 Vpp; incluir a resistência de saída do buffer no erro.
- [ ] Posições do floorplan: CH1–CH4 na borda direita, com os soquetes CH junto à coluna J; calibrador junto ao RP2040, com o CAL na frente da IHM; distribuição dos TPs da seção 7 do floorplan.

**Porta de aceite:** calibrador em 1,000 Vpp ±0,5 %; ESD de ±8 kV em contato sem falha.

## Etapa 8: Matriz de montagem

- [ ] Grade de 10 × 7 nós, 4 soquetes por nó, passo de 19,05 mm.
- [ ] Trilhos de borda com cores normatizadas; trilhas largas para os retornos de GND.
- [ ] Serigrafia de coordenadas (A1…J7), com o A1 no fundo à esquerda.
- [ ] Trilhos do floorplan (FP5): +12 V, +5 V e V_aj no fundo; GND e −12 V na frente; trilho interno a um passo (19,05 mm) da linha de borda; +5 V e −12 V defasados de meio passo; nenhum soquete a menos de 50 mm dos laços quentes; TPs na ponta direita.
- [ ] Furos de apoio M3 nos cantos das células, com espaçadores até a base (FP7).
- [ ] Furo dos soquetes press-fit: a tolerância de ±0,05 mm só vale para furos acabados de 0,55 a 2,0 mm (stackup, ST5).
- [ ] Ligações dos nós em cobre largo na L1 e na L4, em paralelo (stackup, §5).

**Porta de aceite:** resistência de contato < 10 mΩ; continuidade de 100 % dos nós.

## Etapa 9: Blocos fixos com inserção de falhas

- [ ] Projetar cada falha para que a assinatura no osciloscópio seja inequívoca.
- [ ] Garantir que nenhuma combinação de falhas danifique o bloco ou a bancada.
- [ ] Imprimir o esquema do bloco na serigrafia, ao lado do circuito.
- [ ] Bloco A recebe o OUT-ISO por cabo, sem ligação fixa ao T1 (floorplan, FP6).

**Porta de aceite:** cada posição de DIP produz a assinatura esperada, documentada no manual do professor.

## Etapa 10: Portadores de componentes

- [ ] Padrão mecânico: 19 × 38 mm (simples) e 38 × 38 mm (transistor/CI).
- [ ] Serigrafia com símbolo, valor e polaridade.
- [ ] Portador de CI com soquete torneado e desacoplamento embutido.

**Porta de aceite:** encaixe e retirada sem ferramenta; 5.000 ciclos sem perda de contato.

## Etapa 11: Integração e layout

- [ ] Captura completa no KiCad (hierárquica, uma folha por etapa).
- [ ] Stackup JLC04161H-3313 e classes de rede no KiCad; larguras de 50 Ω e de 90 Ω diferencial tiradas da calculadora do fabricante ([stackup](stackup.md), seções 4, 6 e 8).
- [ ] Layout: zona chaveada isolada, microstrip de 50 Ω, via-stitching, cobre térmico; L3 em GND com ilhas de alimentação e L4 só sobre o GND da L3 (stackup, §5).
- [ ] Local do número do pedido na serigrafia, longe dos esquemas didáticos (stackup, ST6).
- [ ] Tampa do floorplan (FP3): peça única em L sobre a zona chaveada, a fronteira, o estágio de saída e as DIPs; faixa opaca sobre as DIPs; altura ≥ 30 mm; fendas de ventilação. Furos de fixação M3 (FP7).
- [ ] DRC/ERC limpos; revisão de layout por par; DFM com o fabricante.
- [ ] Congelar a BOM e atualizar `tools/gerar_bom.py` com os part numbers finais.

**Porta de aceite:** pacote de fabricação aprovado (Gerber, drill, pick-and-place, BOM).

## Etapa 12: Protótipo e bring-up

Ordem de energização: **1 → 2 → 3 → 4 → 5 → 6 → 7 → 8 → 9**. Use uma fonte de bancada com limite de corrente na primeira energização.

**Porta de aceite:** todos os ensaios da seção 8 do CLAUDE.md aprovados.

## Etapa 13: Firmware completo

**Porta de aceite:** todas as funções da seção 5.3 do CLAUDE.md, incluindo calibração de fábrica.

## Etapa 14: Piloto pedagógico

**Porta de aceite:** tempo médio de montagem < 10 min por experimento em 2 turmas; questionário de satisfação aplicado; ajustes registrados.
