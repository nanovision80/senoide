<p align="center">
  <img src="assets/logo/senoide-logo.svg" alt="Senoide — bancada didática de eletrônica analógica" width="640">
</p>

<p align="center">
  <img alt="Status: em desenvolvimento" src="https://img.shields.io/badge/status-em%20desenvolvimento-FFB020?style=for-the-badge">
  <img alt="Versão 0.1.0" src="https://img.shields.io/badge/vers%C3%A3o-0.1.0-2BE38B?style=for-the-badge">
  <img alt="Etapa 0 de 14" src="https://img.shields.io/badge/etapa-0%20%2F%2014%20requisitos-0B1F2A?style=for-the-badge">
  <a href="LICENSE"><img alt="Licença MIT" src="https://img.shields.io/badge/licen%C3%A7a-MIT-blue?style=for-the-badge"></a>
</p>

<p align="center">
  <img alt="Open Hardware" src="https://img.shields.io/badge/open%20hardware-sim-0B1F2A?logo=opensourcehardware&logoColor=white">
  <img alt="KiCad" src="https://img.shields.io/badge/EDA-KiCad-314CB0?logo=kicad&logoColor=white">
  <img alt="PCB 4 camadas" src="https://img.shields.io/badge/PCB-4%20camadas%20%C2%B7%20ENIG-1B5E20">
  <img alt="MCU RP2040" src="https://img.shields.io/badge/MCU-RP2040-A22846?logo=raspberrypi&logoColor=white">
  <img alt="Gerador DDS 1 MHz" src="https://img.shields.io/badge/gerador-DDS%200%2C1%20Hz%E2%80%931%20MHz-2BE38B">
  <img alt="Fontes" src="https://img.shields.io/badge/fontes-%C2%B112%20V%20%C2%B7%20%2B5%20V%20%C2%B7%200%E2%80%9315%20V-FF6F00">
  <img alt="Ripple" src="https://img.shields.io/badge/ripple-%3C1%20mVpp-00897B">
  <img alt="Alimentação SELV" src="https://img.shields.io/badge/alimenta%C3%A7%C3%A3o-SELV%2024%20V%20DC-6A1B9A">
  <img alt="Osciloscópio" src="https://img.shields.io/badge/osciloscópio-ready-0B1F2A">
  <img alt="Experimentos" src="https://img.shields.io/badge/experimentos-18-FFB020">
  <img alt="Idioma" src="https://img.shields.io/badge/idioma-pt--BR-009C3B">
</p>

<p align="center">
  <b>Bancada didática modular para aulas práticas de eletrônica analógica com osciloscópio.</b><br>
  Monte o circuito encaixando componentes, alimente com fontes protegidas, excite com o gerador integrado e veja o resultado na tela.
</p>

<p align="center">
  <a href="website/index.html">🌐 Website</a> ·
  <a href="website/manuais.html">📘 Manuais</a> ·
  <a href="website/experimentos.html">🧪 Experimentos</a> ·
  <a href="bom/senoide-bom-estimada.xlsx">📋 BOM</a> ·
  <a href="hardware/sequencia-de-projeto.md">🛠️ Sequência de projeto</a>
</p>

---

## Sumário

- [O que é](#o-que-é)
- [Destaques](#destaques)
- [Especificações](#especificações)
- [Arquitetura](#arquitetura)
- [Experimentos](#experimentos)
- [Status do projeto](#status-do-projeto)
- [Custo estimado](#custo-estimado)
- [Estrutura do repositório](#estrutura-do-repositório)
- [Como contribuir](#como-contribuir)
- [Licença](#licença)

## O que é

A **Senoide SND-01** é uma bancada didática que reúne numa única placa tudo o que costuma falhar numa aula prática de eletrônica analógica:

1. **Infraestrutura fixa**: fontes simétricas de baixo ruído e protegidas contra curto, gerador de funções DDS e pontos de medição padronizados para o osciloscópio.
2. **Área de montagem modular**: uma matriz de soquetes de 2 mm onde o aluno encaixa **portadores de componentes**, pequenas placas com o símbolo serigrafado. O circuito montado tem a forma do esquemático, sem protoboard e sem "ninho de fios".
3. **Blocos com inserção de falhas**: circuitos clássicos pré-montados com defeitos reais que o professor liga e desliga, para treinar diagnóstico.

## Destaques

- 🔌 **Segura por projeto**: nenhuma tensão de rede na placa (adaptador SELV de 24 V DC) e todos os trilhos suportam curto indefinido.
- 📉 **Medição limpa**: chaveado + LDOs de alto PSRR (LT3045/LT3094) entregam ripple abaixo de 1 mVpp.
- 〰️ **Gerador integrado**: 0,1 Hz a 1 MHz, até 20 Vpp, offset ±10 V, SYNC e varredura para diagramas de Bode.
- 🎯 **Pronta para osciloscópio**: 4 BNCs roteáveis, 40 test points com terra a 5 mm e calibrador de 1 kHz para compensar a ponta.
- 🧩 **Montagem visual**: 70 portadores de componentes, com trilhos coloridos (+12 V vermelho, −12 V azul, +5 V laranja, GND preto, V_aj amarelo).
- 🧰 **Treino de diagnóstico**: 5 blocos com 10 falhas selecionáveis sob tampa trancada.

## Especificações

| Subsistema | Especificação |
|---|---|
| Entrada | 24 V DC SELV, PTC 2,5 A, TVS, proteção contra inversão (diodo ideal) |
| Fonte simétrica | ±12 V / 300 mA, ripple < 1 mVpp, limite de corrente + LED de sobrecarga |
| Fonte lógica | +5 V / 500 mA com limitação de corrente |
| Fonte ajustável | 0–15 V / 0–200 mA (limite ajustável), V e I no display |
| Gerador | Senoidal, triangular, quadrada, pulso · 0,1 Hz–1 MHz · 0–20 Vpp (≤ 100 kHz) · offset ±10 V · 50 Ω / 0 Ω / OUT-PWR 200 mA · OUT-ISO isolado (A, CT, B) · SYNC |
| Medição | 4 BNC (CH1–CH4), 40 TP + 20 TPG, calibrador 1 kHz / 1,000 Vpp |
| Matriz | 10 × 7 nós com 4 soquetes de 2 mm cada, passo de 19,05 mm, 5 trilhos de borda |
| PCB | 4 camadas, ≈ 300 × 220 mm, FR-4 Tg 170, ENIG, plano de terra contínuo |
| Controle | RP2040, OLED 1,3", encoder, USB-C, SWD |
| Mecânica | Moldura de alumínio, tampa de acrílico com trava, organizador com espuma |

A especificação completa e normativa está em [`CLAUDE.md`](CLAUDE.md).

## Arquitetura

```
Adaptador 24 V DC (SELV)
   │
[Proteção de entrada] ── PTC · TVS · diodo ideal
   │
   ├─► Buck ──────► filtro π ─► LT3045 ─► +12 V
   ├─► Inversor ──► filtro π ─► LT3094 ─► −12 V
   ├─► Buck 6 V ──► LDO + limitador ───► +5 V / +3,3 V
   └─► Buck rastreador ─► LM317 ───────► 0–15 V ajustável
                                          │
 RP2040 ─► AD9833 ─► filtro ─► MDAC ─► offset ─► OPA552 ─► OUT / OUT-PWR / OUT-ISO / SYNC
                                          │
              ┌───────────────────────────▼───────────────────────────┐
              │  MATRIZ DE MONTAGEM (portadores 2 mm) + BLOCOS A–E    │
              └───────────────────────────┬───────────────────────────┘
                                          ▼
                       4× BNC · TPs · calibrador ─► OSCILOSCÓPIO
```

## Experimentos

18 experimentos planejados, cada um com **plano de aula** (professor) e **guia de laboratório** (aluno):

| Nº | Experimento | Nº | Experimento |
|---|---|---|---|
| 01 | Instrumentação e compensação da ponta | 10 | Amp-op inversor, não inversor, seguidor |
| 02 | RC: carga e descarga | 11 | Integrador e diferenciador |
| 03 | Filtros RC passa-baixa/alta | 12 | Comparador e Schmitt trigger |
| 04 | Ressonância RLC | 13 | Filtro ativo Sallen-Key |
| 05 | Retificadores | 14 | Oscilador ponte de Wien |
| 06 | Ceifadores e grampeadores | 15 | 555 astável e monoestável |
| 07 | Curva I×V do diodo (modo XY) | 16 | Regulador de tensão |
| 08 | BJT emissor comum | 17 | Amplificador diferencial |
| 09 | Transistor como chave | 18 | Diagnóstico de falhas |

Planos de aula: [`planos-de-aula/`](planos-de-aula/). Guias de laboratório: [`guias-de-laboratorio/`](guias-de-laboratorio/).

## Status do projeto

> **Fase atual: Etapa 0, requisitos e arquitetura (v0.1.0).**

| # | Etapa | Status |
|---|---|---|
| 0 | Requisitos e arquitetura | 🟡 Em andamento |
| 1 | Entrada de energia e proteção | ⚪ Planejada |
| 2 | Pré-reguladores chaveados | ⚪ Planejada |
| 3 | Pós-reguladores lineares | ⚪ Planejada |
| 4 | Fonte ajustável | ⚪ Planejada |
| 5 | Núcleo digital | ⚪ Planejada |
| 6 | Gerador DDS | ⚪ Planejada |
| 7 | Rede de medição | ⚪ Planejada |
| 8 | Matriz de montagem | ⚪ Planejada |
| 9 | Blocos fixos com falhas | ⚪ Planejada |
| 10 | Portadores de componentes | ⚪ Planejada |
| 11 | Integração e layout | ⚪ Planejada |
| 12 | Protótipo e bring-up | ⚪ Planejada |
| 13 | Firmware completo | ⚪ Planejada |
| 14 | Piloto pedagógico | ⚪ Planejada |

Entregáveis já disponíveis:

- [x] Especificação técnica ([`CLAUDE.md`](CLAUDE.md))
- [x] BOM estimada ([`bom/senoide-bom-estimada.xlsx`](bom/senoide-bom-estimada.xlsx))
- [x] Sequência de projeto com portas de aceite ([`hardware/sequencia-de-projeto.md`](hardware/sequencia-de-projeto.md))
- [x] Orçamentos de potência e de ruído, planejamento de frequências, floorplan preliminar, stackup de 4 camadas e revisão de disponibilidade dos componentes ([`hardware/`](hardware/))
- [x] Website com visão geral, manuais e catálogo de experimentos ([`website/`](website/))
- [x] Modelos de plano de aula e guia de laboratório, e o par PA-01/GL-01
- [ ] Esquemáticos (KiCad)
- [ ] Layout da PCB
- [ ] Firmware
- [ ] Protótipo validado

## Custo estimado

Valores da [BOM estimada](bom/senoide-bom-estimada.xlsx) (R$, dez/2026, lote de 20 unidades; ainda sem cotações):

| | R$ |
|---|---:|
| Por bancada | 2.584,10 |
| Por bancada + 10 % de contingência | 2.842,51 |
| Lote de 20 bancadas (com contingência) | 56.850,20 |

Para regenerar a planilha: `python3 tools/gerar_bom.py` (requer `openpyxl`).

## Estrutura do repositório

```
senoide/
├── assets/logo/            logo e ícone (SVG)
├── bom/                    lista de materiais estimada (.xlsx)
├── tools/                  scripts (gerador da BOM)
├── hardware/               sequência de projeto, placa-base, portadores, mecânica
├── firmware/               firmware do RP2040
├── planos-de-aula/         planos de aula (PA-xx) para o professor
├── guias-de-laboratorio/   guias de laboratório (GL-xx) para o aluno
├── website/                site do projeto (em desenvolvimento; publicação a definir)
└── CLAUDE.md               especificação mestre do projeto
```

## Website

O site do projeto (visão geral, manuais e catálogo de experimentos) está **em desenvolvimento** na pasta [`website/`](website/). É HTML/CSS puro, sem build e sem dependência de serviço de hospedagem; o local de publicação ainda será definido. Para visualizar localmente:

```bash
python3 -m http.server -d website 8000
# abra http://localhost:8000
```

## Como contribuir

1. Leia [`CLAUDE.md`](CLAUDE.md), que reúne as especificações, as convenções e a sequência de projeto.
2. Abra uma *issue* descrevendo a proposta (hardware, firmware, aula ou guia).
3. Use mensagens de commit com prefixo de área: `hw:`, `fw:`, `bom:`, `docs:`, `site:`, `aula:`, `guia:`.
4. Para novos planos de aula e guias, parta dos modelos em `planos-de-aula/` e `guias-de-laboratorio/`.

## Licença

Copyright © 2026 nanovision80. Distribuído sob a **Licença MIT**; o texto integral está em [`LICENSE`](LICENSE).

**O que a licença cobre:** todo o conteúdo deste repositório, ou seja, projeto de hardware (esquemáticos, PCB e mecânica), firmware, scripts, BOM, website, manuais, planos de aula e guias de laboratório.

| | |
|---|---|
| ✅ **Permitido** | Usar, copiar, modificar, mesclar, publicar, distribuir, sublicenciar e vender, inclusive para fins comerciais (por exemplo, fabricar e vender bancadas ou usar o material em cursos pagos) |
| 📌 **Condição** | Manter o aviso de copyright e o texto da licença em todas as cópias ou partes substanciais |
| ⚠️ **Sem garantia** | O projeto é fornecido "no estado em que se encontra", sem garantias; os autores não respondem por danos decorrentes do uso |

**Como dar o crédito** em trabalhos derivados (forks, placas fabricadas, apostilas):

> Baseado no projeto Senoide SND-01 (https://github.com/nanovision80/senoide), © 2026 nanovision80, licença MIT.

**Segurança.** O projeto foi especificado para operar exclusivamente com alimentação SELV de 24 V DC. Quem fabrica, monta ou modifica uma bancada é responsável por validá-la; modificações que introduzam tensão de rede estão fora do escopo do projeto.

**Marcas de terceiros.** Nomes de fabricantes, componentes e ferramentas citados (Texas Instruments, Analog Devices, Raspberry Pi, KiCad e outros) pertencem a seus respectivos donos e aparecem apenas como referência técnica.

> Nota: a MIT é uma licença de software amplamente usada também em hardware aberto. Se no futuro for preferível uma licença específica de hardware com termos igualmente permissivos, a equivalente é a [CERN-OHL-P v2](https://ohwr.org/cern_ohl_p_v2.txt).
