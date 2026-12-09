# Placa-base (KiCad)

Projeto da placa principal da Senoide SND-01. Ainda não iniciado: começa na **etapa 1** da [sequência de projeto](../sequencia-de-projeto.md).

## Organização prevista do esquemático hierárquico

| Folha | Conteúdo | Etapa |
|---|---|---|
| `01-entrada.kicad_sch` | Proteção de entrada | 1 |
| `02-pre-reguladores.kicad_sch` | Buck, inversor, buck 6 V, rastreador | 2 |
| `03-ldos.kicad_sch` | LT3045, LT3094, +5 V, +3,3 V, LEDs | 3 |
| `04-fonte-ajustavel.kicad_sch` | LM317, limitação, INA180 | 4 |
| `05-digital.kicad_sch` | RP2040, flash, USB, SWD, IHM | 5 |
| `06-gerador.kicad_sch` | AD9833, filtro, MDAC, offset, OPA552 | 6 |
| `07-medicao.kicad_sch` | BNCs, TPs, ESD, calibrador | 7 |
| `08-matriz.kicad_sch` | Matriz e trilhos | 8 |
| `09-blocos.kicad_sch` | Blocos A–E e DIPs de falha | 9 |

Arquivos de produção (Gerber, drill, pick-and-place) são gerados em `producao/`, que fica no `.gitignore`; publique-os como anexos de *release*.
