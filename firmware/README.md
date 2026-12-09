# Firmware (RP2040)

Firmware em C/C++ com o Pico SDK. Desenvolvimento previsto para as etapas 5, 6 e 13.

## Funções

- Controle do gerador: AD9833 (frequência e forma), AD5443 (amplitude), MCP4822 (offset).
- Varredura linear/logarítmica de frequência, para diagramas de Bode no osciloscópio.
- Interface com OLED 1,3", encoder e 3 teclas.
- Calibrador de 1 kHz por PWM.
- Leitura de V e I da fonte ajustável (ADC + INA180).
- Modo "dica": sugere V/div, s/div e disparo para cada experimento.
- Console serial USB e calibração de fábrica gravada na flash.

A especificação completa está no [`CLAUDE.md`](../CLAUDE.md), seção 5.3.
