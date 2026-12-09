# PA-01 — Instrumentação: osciloscópio, ponta de prova e bancada

| Campo | Valor |
|---|---|
| Guia do aluno | [GL-01](../guias-de-laboratorio/GL-01-instrumentacao-e-ponta-de-prova.md) |
| Duração | 100 min (2 × 50 min) |
| Público | Primeira aula prática de eletrônica analógica |
| Pré-requisitos | Tensão, corrente, lei de Ohm; noção de sinal periódico (período, frequência, amplitude) |
| Bancada | Senoide SND-01 + osciloscópio de 2 canais (≥ 20 MHz) + 2 pontas ×1/×10 |
| Versão | 0.1 |

## 1. Objetivos de aprendizagem

Ao final da aula, o aluno será capaz de:

1. Identificar as áreas da bancada: fontes, gerador, matriz, medição e blocos fixos.
2. Compensar corretamente uma ponta de prova ×10 usando o calibrador de 1 kHz.
3. Medir amplitude, período e frequência de um sinal com os cursores e as medidas automáticas.
4. Explicar por que o laço de terra longo (garra jacaré) introduz ruído e distorção na medição.
5. Relacionar impedância de saída do gerador (50 Ω) com a amplitude observada sob carga.

## 2. Conteúdos

- Controles verticais (V/div, acoplamento AC/DC, ×1/×10), horizontais (s/div) e de disparo.
- Compensação da ponta de prova: capacitância de entrada do osciloscópio × capacitor de compensação.
- Terra da ponta: garra jacaré × mola de terra (área do laço, indutância).
- Impedância de saída do gerador e divisor de tensão com a carga.

## 3. Materiais

| Item | Quantidade por bancada |
|---|---|
| Portador `R-100Ω` (dois em paralelo formam a carga de 50 Ω) | 2 |
| Cabo BNC–BNC 50 Ω | 1 |
| Ponta de prova ×10 com mola de terra | 2 |

## 4. Preparação do professor (antes da aula)

- [ ] Ligar as bancadas e conferir LEDs de trilho (todos verdes).
- [ ] Deixar as pontas **descompensadas** de propósito (girar o trimmer), para que a correção seja visível.
- [ ] Conferir que todas as chaves DIP de falha estão desligadas.
- [ ] Separar as molas de terra das pontas.

## 5. Sequência didática

| Tempo | Momento | Atividade do professor | Atividade do aluno |
|---|---|---|---|
| 0–10 min | Abertura | Pergunta motivadora: "o osciloscópio sempre mostra a verdade?". Apresenta a bancada e as regras de segurança | Responde, levanta hipóteses |
| 10–25 min | Demonstração | Projeta o osciloscópio; mostra o calibrador com ponta descompensada (sobre e subcompensada) | Observa e anota |
| 25–45 min | Prática A–B | Circula, confere a compensação de cada grupo | GL-01 partes A e B |
| 45–70 min | Prática C | Pede que os grupos comparem os resultados de ruído com garra × mola | GL-01 parte C |
| 70–85 min | Prática D | Discute o efeito da carga de 50 Ω | GL-01 parte D |
| 85–100 min | Fechamento | Sistematiza no quadro: compensação, terra curto, impedância de saída | Responde às questões do GL-01 |

## 6. Resultados esperados no osciloscópio

| Medida | Valor esperado |
|---|---|
| Calibrador, ponta compensada | Quadrada de 1,000 Vpp, 1,000 kHz, cantos retos |
| Trilho +12 V, acoplamento AC, garra jacaré de 15 cm | 5–20 mVpp de "ruído" (captação pelo laço) |
| Trilho +12 V, acoplamento AC, mola de terra | < 1 mVpp (limitado pelo ruído do próprio osciloscópio) |
| Gerador 1 kHz, 2,00 Vpp, sem carga | 2,00 Vpp |
| Mesmo sinal com carga de 50 Ω (2 × 100 Ω em paralelo) | ≈ 1,00 Vpp (divisor 50 Ω / 50 Ω) |

## 7. Erros comuns e intervenções

| Sintoma observado | Causa provável | Intervenção |
|---|---|---|
| Amplitude 10× maior ou menor | Atenuação da ponta configurada errada no osciloscópio | Conferir ×10 no menu do canal |
| Traço "correndo" na tela | Disparo em AUTO sem nível adequado ou fonte de disparo errada | Usar SYNC do gerador como fonte externa |
| Ruído alto mesmo com mola | Acoplamento DC com V/div grande | Usar acoplamento AC e 1–2 mV/div |
| Amplitude não cai com a carga | Jumper de saída em 0 Ω | Conferir jumper 50 Ω / 0 Ω do gerador |

## 8. Avaliação

- Formativa: conferência da compensação de cada grupo (fotografia da tela).
- Questões do GL-01 (relatório curto): valor 2,0 pontos.

## 9. Segurança

- Bancada SELV (24 V DC); nenhuma tensão de rede na placa.
- Não conectar o terra da ponta a nenhum ponto que não seja GND da bancada.
- Manter a tampa de acrílico fechada.

## 10. Referências

- Manual do usuário da Senoide SND-01 (website do projeto, seção Manuais).
- Manual do osciloscópio utilizado no laboratório.
