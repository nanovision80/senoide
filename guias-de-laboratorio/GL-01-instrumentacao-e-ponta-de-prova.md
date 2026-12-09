# GL-01 — Instrumentação: osciloscópio, ponta de prova e bancada

**Grupo:** ____________________ **Bancada nº:** ____ **Data:** ___/___/______

## Objetivos

- Compensar a ponta de prova ×10.
- Medir amplitude, período e frequência com cursores e medidas automáticas.
- Comparar o ruído medido com garra jacaré e com mola de terra.
- Observar o efeito da impedância de saída do gerador sob carga.

## Material

| Item | Qtd |
|---|---|
| Bancada Senoide SND-01 | 1 |
| Osciloscópio de 2 canais | 1 |
| Ponta de prova ×10 com mola de terra | 2 |
| Portador `R-100Ω` | 2 |
| Cabo BNC–BNC 50 Ω | 1 |

## Segurança

- Monte e altere o circuito com a bancada **desligada** (chave POWER).
- O terra (garra ou mola) da ponta vai **somente** em pontos GND (TPG ou trilho preto).
- Se um LED de trilho ficar vermelho (sobrecarga), desligue e revise a montagem.

## Fundamentação (resumo)

A ponta ×10 forma um divisor RC com a entrada do osciloscópio. Quando as constantes de tempo dos dois ramos são iguais, a ponta está **compensada** e reproduz a forma de onda sem distorção. A garra de terra longa forma um laço que capta campos magnéticos e acrescenta ruído; a mola de terra reduz a área desse laço. O gerador tem resistência interna de 50 Ω: com uma carga de 50 Ω, metade da tensão fica no gerador.

## Procedimento

### Parte A — Conhecendo a bancada

1. Com a bancada desligada, localize: conector de entrada, chave POWER, LEDs de trilho, gerador (display e encoder), BNCs CH1–CH4, calibrador, matriz e blocos A–E.
2. Ligue a bancada. Todos os LEDs de trilho devem ficar **verdes**.

### Parte B — Compensação da ponta

1. Configure o canal 1 em ×10, acoplamento DC, 200 mV/div, 200 µs/div.
2. Conecte a ponta ao terminal **CAL 1 kHz** e o terra ao **TPG** ao lado.
3. Desenhe a forma de onda observada **antes** do ajuste:

   ```
   (esboço)
   ```

4. Gire o trimmer da ponta até obter cantos retos. Desenhe a forma de onda **depois** do ajuste.
5. Meça:

| Medida | Esperado | Cursores | Medida automática |
|---|---|---|---|
| Amplitude (Vpp) | 1,000 V | | |
| Período | 1,000 ms | | |
| Frequência | 1,000 kHz | | |

6. Repita a compensação para a ponta do canal 2.

### Parte C — Terra da ponta e ruído

1. Canal 1: ×10, acoplamento **AC**, 2 mV/div, 1 µs/div.
2. Meça o ruído do trilho **+12 V** (TP do trilho vermelho) usando a **garra jacaré** de terra no TPG mais próximo. Anote o valor pico a pico.
3. Troque a garra pela **mola de terra** e repita a medida.

| Configuração de terra | Ruído medido (mVpp) |
|---|---|
| Garra jacaré (≈ 15 cm) | |
| Mola de terra (≈ 5 mm) | |

### Parte D — Impedância de saída do gerador

1. Configure o gerador: senoidal, 1 kHz, 2,00 Vpp, offset 0 V, saída **50 Ω** (jumper JP do gerador).
2. Ligue a saída OUT ao CH1 da bancada com o cabo BNC–BNC e roteie o CH1 até o nó **A1** da matriz.
3. Meça a amplitude **sem carga**.
4. Desligue a bancada, encaixe os dois portadores `R-100Ω` em paralelo entre **A1** e o trilho **GND**, religue e meça de novo.

| Condição | Amplitude esperada (Vpp) | Amplitude medida (Vpp) |
|---|---|---|
| Sem carga | 2,00 | |
| Carga de 50 Ω | | |

## Questões

1. Por que a ponta descompensada deforma uma onda quadrada, mas quase não altera uma senoide de baixa frequência?
2. Explique, com base na lei de Faraday, por que a mola de terra reduz o ruído medido.
3. Calcule a amplitude esperada com a carga de 50 Ω e compare com a medida. Qual seria a amplitude com carga de 1 kΩ?
4. Em que situação vale a pena usar a ponta ×1 em vez da ×10?

## Conclusão

…
