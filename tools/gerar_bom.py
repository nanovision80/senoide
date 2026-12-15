#!/usr/bin/env python3
"""Gera bom/senoide-bom-estimada.xlsx — lista estimada de materiais da bancada Senoide SND-01.

Fonte única da BOM: edite as listas abaixo e rode novamente
    python3 tools/gerar_bom.py
Os totais da planilha são fórmulas (recalculadas ao abrir no Excel/LibreOffice).
Preços: estimativas em R$ (dez/2026), lote de 20 bancadas, não são cotações.

Cada item tem um componente recomendável (o da especificação) e um substituto,
com a compatibilidade entre os dois. Política de compra e motivo de cada troca:
hardware/selecao-de-componentes.md.
"""
from pathlib import Path

from openpyxl import Workbook
from openpyxl.cell.cell import MergedCell
from openpyxl.comments import Comment
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "bom" / "senoide-bom-estimada.xlsx"

FONT = "Arial"
NAVY = "0B1F2A"
GREEN = "2BE38B"
F_HDR = Font(name=FONT, bold=True, color="FFFFFF")
F_TITLE = Font(name=FONT, bold=True, size=14, color=NAVY)
F_TXT = Font(name=FONT)
F_BOLD = Font(name=FONT, bold=True)
F_INPUT = Font(name=FONT, color="0000FF")
F_LINK = Font(name=FONT, color="008000")
F_NOTE = Font(name=FONT, italic=True, size=9, color="555555")
FILL_HDR = PatternFill("solid", fgColor=NAVY)
FILL_KEY = PatternFill("solid", fgColor="FFFF00")
FILL_TOT = PatternFill("solid", fgColor="E8FFF3")
THIN = Side(style="thin", color="B0BEC5")
BOX = Border(top=THIN, bottom=THIN, left=THIN, right=THIN)
BRL = '"R$" #,##0.00;("R$" #,##0.00);-'
PCT = "0.0%"

SUBSISTEMAS = [
    "01 Entrada de energia",
    "02 Pré-reguladores chaveados",
    "03 Pós-reguladores lineares",
    "04 Fonte ajustável",
    "05 Núcleo digital",
    "06 Gerador DDS",
    "07 Medição e proteção",
    "08 Matriz de montagem",
    "09 Blocos fixos com falhas",
    "10 Passivos gerais",
    "11 Fabricação e montagem",
    "12 Portadores de componentes",
    "13 Acessórios e cabos",
    "14 Mecânica",
]

# Compatibilidade do substituto com o recomendável.
COMPATIBILIDADE = [
    ("Pino a pino", "Entra no mesmo footprint, sem mudar o esquemático."),
    ("Outro footprint", "Mesma função; exige footprint alternativo na PCB (prever na etapa 11)."),
    ("Outro circuito", "Exige mudança de esquemático (componentes ou topologia)."),
    ("Equivalente", "Item genérico: qualquer peça que atenda à descrição."),
    ("—", "Serviço ou item sem substituto definido."),
]

# (subsistema_idx, ref, descrição, fabricante recomendável, PN recomendável,
#  substituto, compatibilidade, encapsulamento, qtd, preço unit., observação)
BOM = [
    (1, "J1", "Conector DC jack 5,5×2,1 mm, ≥ 3 A", "CUI Devices", "PJ-102AH",
     "DC-005 genérico (conferir corrente ≥ 2 A)", "Outro footprint", "THT", 1, 4.50, ""),
    (1, "F1", "Fusível PTC rearmável 2,5 A, ≥ 60 V", "Littelfuse", "RXEF250",
     "Bourns MF-RX250", "Pino a pino", "THT", 1, 3.00,
     "Ihold ≈ 2,0 A a 50 °C (c); conferir o passo dos terminais"),
    (1, "D1", "TVS unidirecional 24 V, 600 W", "Littelfuse", "SMBJ24A",
     "Littelfuse SMCJ24A (1500 W)", "Outro footprint", "SMB", 1, 1.80,
     "Vc 38,9 V: mantém o VIN do U3 abaixo de 60 V"),
    (1, "L9", "Choque de modo comum na entrada, ≥ 1 mH, ≥ 2 A", "Würth Elektronik", "WE-CMB (série)",
     "Choque toroidal genérico ≥ 1 mH / ≥ 2 A", "Outro footprint", "THT", 1, 6.00,
     "Bloqueia a corrente de modo comum do adaptador (orçamento de ruído, R3)"),
    (1, "U1", "Controlador de diodo ideal 3–65 V (proteção contra inversão)", "Texas Instruments", "LM74700-Q1",
     "MOSFET P IRF5305S + zener de 12 V no gate (dispensa U1)", "Outro circuito", "SOT-23-6", 1, 9.00, ""),
    (1, "Q1", "MOSFET N ≥ 55 V, RDS(on) ≤ 10 mΩ", "Infineon", "BSC028N06NS",
     "Infineon IRF3205S (55 V, 8 mΩ)", "Outro footprint", "TDSON-8", 1, 7.50,
     "Na solução discreta do U1, Q1 é o MOSFET P"),
    (1, "SW1", "Chave gangorra de painel 3 A", "Genérico", "KCD1-101",
     "KCD11 (mini)", "Outro footprint", "Painel", 1, 3.00, "O substituto muda o recorte do painel"),
    (1, "LED1", "LED verde POWER", "Genérico", "LED 0805 verde",
     "LED 0603 verde", "Outro footprint", "0805", 1, 0.20, ""),
    (2, "U2", "Buck 60 V / 3,5 A sincronizável (RT/CLK) → +15,5 V", "Texas Instruments", "TPS54360DDAR",
     "TI TPS54560DDAR (5 A)", "Pino a pino", "HSOIC-8", 1, 12.00, "Não síncrono: roda livre em D12"),
    (2, "U3", "Buck 60 V / 3,5 A em topologia inversora → −15,5 V", "Texas Instruments", "TPS54360DDAR",
     "TI TPS54560DDAR (5 A)", "Pino a pino", "HSOIC-8", 1, 12.00,
     "VIN do CI vê Vin + |Vout| ≈ 42 V (54 V no surto); relógio acoplado por 10 pF"),
    (2, "U4", "Buck 60 V / 3,5 A → +6 V (+5 V e +3,3 V)", "Texas Instruments", "TPS54360DDAR",
     "TI TPS54560DDAR (5 A)", "Pino a pino", "HSOIC-8", 1, 12.00,
     "Troca o TPS62933 (VIN máx. 30 V, abaixo do grampo de 38,9 V da TVS)"),
    (2, "U5", "Buck 60 V / 3,5 A rastreador da fonte ajustável", "Texas Instruments", "TPS54360DDAR",
     "TI TPS54560DDAR (5 A)", "Pino a pino", "HSOIC-8", 1, 12.00, "Reduz a dissipação do LM317"),
    (2, "D12–D15", "Diodo Schottky 3 A / 100 V (roda livre dos pré-reguladores)", "onsemi", "MBRS3100T3G",
     "SS310 genérico (SMB)", "Pino a pino", "SMB", 4, 1.00, "100 V por causa do inversor (até 54 V no surto)"),
    (2, "L1–L4", "Indutor blindado 33 µH, Isat ≥ 2 A (confirmar na etapa 2)", "Bourns", "SRR1260-330M",
     "Würth WE-PD 1260 (série) ou blindado genérico 12×12 mm", "Outro footprint", "SMD 12×12", 4, 5.50,
     "33 µH deixa o limiar do Eco-mode abaixo da carga em vazio de U2 e U3 (R5)"),
    (2, "C (pré-reg.)", "Cerâmico 10 µF / 50 V X7R", "Murata", "GRM32ER71H106KA12L",
     "Samsung CL32B106KBJNNNE", "Pino a pino", "1210", 28, 1.20,
     "Entrada e saída dos 4 conversores e filtros π; 6 na saída do inversor (R2)"),
    (2, "L5–L8", "Indutor do filtro π 4,7 µH, Isat ≥ 1 A, DCR ≤ 0,1 Ω", "Bourns", "SRR6028 (série)",
     "Sunlord SWPA6045 (série)", "Outro footprint", "SMD 6×6", 4, 1.50,
     "Atenuação ≥ 40 dB em 400 kHz (orçamento de ruído, R1)"),
    (2, "C_d", "Eletrolítico de alumínio 100 µF / 35 V, ESR 0,2–1 Ω (amortece o filtro π)", "Panasonic",
     "EEE-FK1V101P", "Eletrolítico SMD genérico 100 µF / 35 V (6,3×7,7)", "Pino a pino", "SMD 6,3 mm", 4, 0.80,
     "Não usar polímero: a ESR baixa não amortece o LC (R1)"),
    (2, "FB1–FB6", "Ferrite bead 600 Ω @ 100 MHz, ≥ 2 A (picos acima de 10 MHz)", "Murata", "BLM31KN601SN1L",
     "Ferrite bead 1206 genérica, 600 Ω / ≥ 2 A", "Pino a pino", "1206", 6, 0.40,
     "Não atenua 400 kHz; a fundamental fica com L5–L8"),
    (2, "X2", "Oscilador 4,000 MHz 3,3 V (relógio de sincronismo dos pré-reguladores)", "ECS", "ECS-2520MV (série)",
     "Oscilador 4 MHz 3,3 V genérico (3225/5032)", "Outro footprint", "2520", 1, 5.00,
     "Planejamento de frequências, F2"),
    (2, "U25", "Contador Johnson de década 74HC (4 MHz → 400 kHz em fases de 36°)", "Texas Instruments",
     "CD74HC4017M", "Nexperia 74HC4017D", "Pino a pino", "SOIC-16", 1, 1.50,
     "Não usar o CD4017 (série 4000): é lento em 3,3 V"),
    (3, "U6", "LDO ultra baixo ruído +12 V / 500 mA (ILIM, PGOOD)", "Analog Devices", "LT3045EDD#PBF",
     "TI TPS7A4701 + limitador de corrente externo", "Outro circuito", "DFN-10", 1, 48.00,
     "ILIM em 400 mA. Peça crítica: comprar no LCSC/distribuidor ou testar o lote"),
    (3, "U7", "LDO ultra baixo ruído −12 V / 500 mA (ILIM, PGOOD)", "Analog Devices", "LT3094EDD#PBF",
     "TI TPS7A3301 + limitador de corrente externo", "Outro circuito", "DFN-10", 1, 52.00,
     "ILIM em 400 mA. Peça crítica: comprar no LCSC/distribuidor ou testar o lote"),
    (3, "U8", "LDO +5 V / 1,2 A, VIN até 18 V", "STMicroelectronics", "LDL1117S50R",
     "AMS1117-5.0 (exige U4 ≥ 6,5 V)", "Pino a pino", "SOT-223", 1, 2.50,
     "Troca o AP7361C-50 (VIN máx. 6 V, sem folga com U4 em 6 V)"),
    (3, "U9", "Chave limitadora de corrente 2,5–6,5 V, limite ajustável (+5 V)", "Texas Instruments",
     "TPS2553DBVR", "Silergy SY6280AAC", "Outro footprint", "SOT-23-6", 1, 3.00,
     "Limite em 600 mA com religamento automático; não usar a versão -1, que trava desligada"),
    (3, "U10", "LDO +3,3 V / 1,2 A (MCU)", "STMicroelectronics", "LDL1117S33R",
     "AMS1117-3.3", "Pino a pino", "SOT-223", 1, 2.00, "Resolve P2 (TJ do AP2112K em SOT-23-5)"),
    (3, "LED2–LED5", "LED bicolor de status de trilho (OK/sobrecarga)", "Genérico", "LED bicolor vermelho/verde SMD",
     "2 LEDs 0805 (verde e vermelho)", "Outro footprint", "SMD", 4, 0.60, ""),
    (3, "Q3–Q6", "MOSFET N de sinal (driver de LED)", "onsemi", "BSS138",
     "2N7002 genérico", "Pino a pino", "SOT-23", 4, 0.30, ""),
    (4, "U11", "Regulador linear ajustável 1,5 A", "Texas Instruments", "LM317T",
     "LM317T de segunda fonte (ST, UTC, HTC)", "Pino a pino", "TO-220", 1, 2.50,
     "C_ADJ obrigatório pelo ruído (R4)"),
    (4, "Q2, Q7", "Transistor NPN de limitação de corrente", "onsemi", "MMBT3904",
     "MMBT2222A genérico", "Pino a pino", "SOT-23", 2, 0.20, ""),
    (4, "U12", "Amplificador de shunt (corrente no display)", "Texas Instruments", "INA180A2IDBVR",
     "TI INA219 (I²C, mede V e I)", "Outro circuito", "SOT-23-5", 1, 5.00, ""),
    (4, "RV1", "Potenciômetro multivoltas 5 kΩ (tensão)", "Genérico", "WXD3-13-2W 5 kΩ",
     "Bourns 3590S-2-502L", "Equivalente", "Painel", 1, 12.00, ""),
    (4, "RV2", "Potenciômetro 1 kΩ (limite de corrente)", "Genérico", "WH148 B1K",
     "Alpha 16 mm B1K", "Equivalente", "Painel", 1, 4.00, ""),
    (4, "HS1", "Dissipador TO-220 ≤ 10 °C/W", "Genérico", "Extrudado para TO-220",
     "Qualquer dissipador TO-220 ≤ 10 °C/W", "Equivalente", "THT", 1, 5.00, ""),
    (5, "U13", "MCU dual-core Cortex-M0+", "Raspberry Pi", "RP2040",
     "Módulo Raspberry Pi Pico soldado pelas bordas (dispensa U14 e Y1)", "Outro circuito", "QFN-56", 1, 7.00, ""),
    (5, "U14", "Flash QSPI 16 Mbit", "Winbond", "W25Q16JVSSIQ",
     "GigaDevice GD25Q16CSIG", "Pino a pino", "SOIC-8", 1, 3.00, "Conferir o boot2 do Pico SDK"),
    (5, "Y1", "Cristal 12 MHz", "Abracon", "ABM8-272-T3",
     "Cristal 12 MHz 3225 genérico (CL ≈ 10 pF)", "Pino a pino", "3225", 1, 2.00, ""),
    (5, "DISP1", "Display OLED 1,3\" 128×64 I²C (SH1106)", "Genérico", "Módulo OLED 1,3\" SH1106",
     "Módulo OLED 0,96\" SSD1306", "Outro footprint", "Módulo", 1, 28.00, "O substituto muda o driver no firmware"),
    (5, "ENC1", "Encoder rotativo com chave", "Alps Alpine", "EC11E (série)",
     "EC11 genérico (20 pulsos)", "Pino a pino", "THT", 1, 6.00, ""),
    (5, "SW2–SW4", "Chave táctil 6×6 mm", "Genérico", "Táctil 6×6×5 mm",
     "Táctil 12×12 mm com capa", "Outro footprint", "THT", 3, 0.30, ""),
    (5, "J2", "Receptáculo USB-C 16 pinos (firmware/serial)", "GCT", "USB4105-GF-A",
     "HRO TYPE-C-31-M-12", "Outro footprint", "SMD", 1, 4.00, ""),
    (5, "U15", "Proteção ESD para USB", "STMicroelectronics", "USBLC6-2SC6",
     "SRV05-4 genérico", "Pino a pino", "SOT-23-6", 1, 1.50, "Conferir a pinagem"),
    (5, "J3", "Conector SWD", "Genérico", "Header 2×5, 1,27 mm",
     "Barra de pinos 1×3, 2,54 mm", "Outro footprint", "SMD", 1, 4.00, ""),
    (6, "U16", "Gerador DDS 28 bits, 25 MHz", "Analog Devices", "AD9833BRMZ",
     "ADI AD9834BRUZ", "Outro footprint", "MSOP-10", 1, 42.00,
     "Muito comum no AliExpress, mas há falsificados: testar o lote"),
    (6, "X1", "Oscilador 25 MHz 3,3 V", "ECS", "ECS-2520MV (série)",
     "Oscilador 25 MHz 3,3 V genérico (3225)", "Outro footprint", "2520", 1, 6.00, ""),
    (6, "U17", "DAC multiplicador 12 bits (amplitude)", "Analog Devices", "AD5443YRMZ",
     "TI DAC7811IDGS", "Pino a pino", "MSOP-10", 1, 38.00, ""),
    (6, "U18", "DAC 12 bits duplo SPI (offset / referência)", "Microchip", "MCP4822-E/SN",
     "Microchip MCP4922-E/SL (referência externa)", "Outro footprint", "SOIC-8", 1, 14.00, "Ganho 1× em 3,3 V (P9)"),
    (6, "U19, U20", "Amp-op duplo de precisão 36 V (filtro, soma de offset)", "Texas Instruments", "OPA2192IDR",
     "TI LM4562MA (não é rail-to-rail; Iq maior)", "Pino a pino", "SOIC-8", 2, 22.00, ""),
    (6, "U21", "Amp-op de potência 200 mA, 24 V/µs (estágio de saída)", "Texas Instruments", "OPA552FA",
     "TI BUF634A dentro do laço de U20", "Outro circuito", "DDPAK-7", 1, 38.00, "Peça crítica (P6)"),
    (6, "U22", "Comparador rápido (SYNC e onda quadrada)", "Texas Instruments", "TLV3501AIDBVR",
     "TI TLV3201AIDBVR (40 ns)", "Outro footprint", "SOT-23-6", 1, 9.00,
     "Pulso de 1 % em 1 MHz dura 10 ns: só o TLV3501 chega perto; o substituto limita o duty mínimo (F5)"),
    (6, "L/C filtro", "Filtro de reconstrução elíptico 7ª ordem (indutores + C0G)", "Murata / TDK",
     "LQH32C (série) + C0G", "Indutores SMD genéricos ±5 % + C0G", "Equivalente", "0805/1210", 1, 6.00, "Conjunto"),
    (6, "J4, J5", "BNC fêmea 50 Ω, PCB, ângulo reto (OUT, SYNC)", "Amphenol RF", "031-5431",
     "BNC fêmea 50 Ω de PCB genérico (90°)", "Outro footprint", "THT", 2, 14.00, ""),
    (6, "J6", "Saída de potência OUT-PWR (soquetes 2 mm)", "Genérico", "Soquete 2 mm isolado (o dos trilhos)",
     "Banana 2 mm de painel", "Outro footprint", "THT", 2, 1.00, ""),
    (6, "T1", "Transformador de isolação 1:1+1 (derivação central), 2 VA, 50/60 Hz, só baixa tensão — saída OUT-ISO",
     "Enrolador local (sob encomenda)", "EI-30: 12 V : 12 V + 12 V",
     "Toroidal sob encomenda, mesma especificação", "Outro footprint", "THT", 1, 35.00,
     "Não usar transformador de rede invertido: o enrolamento de 127/220 V ficaria com tensão perigosa"),
    (6, "J11", "Saída OUT-ISO (soquetes 2 mm: A, CT, B)", "Genérico", "Soquete 2 mm isolado (o dos trilhos)",
     "Banana 2 mm de painel", "Outro footprint", "THT", 3, 1.00, ""),
    (7, "J7–J10", "BNC fêmea 50 Ω, PCB (canais de medição CH1–CH4)", "Amphenol RF", "031-5431",
     "BNC fêmea 50 Ω de PCB genérico (90°)", "Outro footprint", "THT", 4, 14.00, ""),
    (7, "TP1–TP40", "Test point em laço (sinal)", "Keystone", "5010/5014",
     "Test point em laço genérico (padrão Keystone)", "Pino a pino", "THT", 40, 1.20, ""),
    (7, "TPG1–TPG20", "Test point de terra (mola da ponta)", "Keystone", "5011",
     "Test point preto genérico (padrão Keystone)", "Pino a pino", "THT", 20, 1.20, ""),
    (7, "D2–D11", "Diodo ESD bidirecional 15 V, baixa capacitância (16 pF)", "Nexperia", "PESD15VL1BA",
     "Littelfuse SD15C-01FTG", "Pino a pino", "SOD-323", 10, 0.80, "O substituto tem capacitância maior: conferir"),
    (7, "JP1–JP4", "Barra de pinos + jumpers (roteamento dos BNCs)", "Genérico", "Barra de pinos 2,54 mm + jumpers",
     "Equivalente genérico", "Equivalente", "2,54 mm", 1, 5.00, "Conjunto"),
    (7, "U23", "Buffer do calibrador 1 kHz", "Texas Instruments", "SN74LVC1G125DBVR",
     "Nexperia 74LVC1G125GV", "Pino a pino", "SOT-23-5", 1, 0.80,
     "Alimentado por U24: a amplitude do calibrador é a VCC do buffer"),
    (7, "U24", "Referência de tensão 2,5 V, 0,1 % (alimenta U23)", "Texas Instruments", "LM4040A25IDBZR",
     "TI REF3025AIDBZR (0,2 %)", "Outro circuito", "SOT-23", 1, 3.00,
     "Sem ela, a VCC de ±2 % impede o 1,000 Vpp ±0,5 %"),
    (7, "R cal", "Resistor de precisão 0,1 % (divisor 1,000 Vpp)", "Vishay", "TNPW0603 (série)",
     "Yageo RT0603BRD07 (série)", "Pino a pino", "0603", 2, 1.00, ""),
    (8, "S (nós)", "Soquete 2 mm press-fit dourado (nós da matriz)", "Genérico", "Soquete 2 mm de PCB, dourado",
     "Soquete banana 2 mm de painel com porca, dourado", "Outro footprint", "THT", 280, 0.90,
     "10×7 nós × 4 soquetes; validar 5.000 ciclos na etapa 8"),
    (8, "S (trilhos)", "Soquete 2 mm isolado colorido (trilhos)", "Genérico", "Soquete 2 mm isolado de PCB, 5 cores",
     "Soquete banana 2 mm isolado de painel", "Outro footprint", "THT", 60, 1.80, "5 trilhos × 12"),
    (9, "Bloco A", "Retificador em ponte + filtro (4 diodos, 470 µF, carga)", "Genérico", "1N4007 ×4 + 470 µF / 25 V",
     "1N4004 ×4", "Pino a pino", "THT", 1, 6.00, "Falhas: diodo aberto, C seco"),
    (9, "Bloco B", "Amplificador BJT emissor comum (transistor, R, C)", "Genérico", "BC547B",
     "BC548B ou BC549B", "Pino a pino", "THT", 1, 5.00, "Falhas: C_E aberto, R_B2 aberto, C acopl. em curto"),
    (9, "Bloco C", "Amp-op inversor/não inversor (amp-op, R)", "Texas Instruments", "TL072",
     "TL082", "Pino a pino", "THT", 1, 8.00, "Falhas: realimentação aberta, −V ausente"),
    (9, "Bloco D", "Oscilador ponte de Wien (amp-op, controle de ganho)", "Texas Instruments", "TL072",
     "TL082", "Pino a pino", "THT", 1, 9.00, "Falha: controle de ganho desativado"),
    (9, "Bloco E", "Regulador série zener + transistor", "Genérico", "BD139 + zener 1 W",
     "TIP31C + zener 1 W", "Outro footprint", "THT", 1, 6.00, "Falhas: zener aberto, transistor com fuga"),
    (9, "SW5–SW9", "Chave DIP 4 vias (inserção de falhas)", "Genérico", "DIP 4 vias, 2,54 mm",
     "Barra de pinos + jumpers", "Outro footprint", "THT", 5, 2.50, ""),
    (10, "R (geral)", "Resistores SMD 1 % (estimativa agregada)", "Yageo", "RC0603FR (série)",
     "UniOhm 0603WAF (série)", "Pino a pino", "0603", 120, 0.03, ""),
    (10, "C (geral)", "Capacitores cerâmicos X7R/C0G (estimativa agregada)", "Samsung", "CL10 (série)",
     "Murata GRM18 (série)", "Pino a pino", "0603/0805", 110, 0.08, ""),
    (10, "C (eletrol.)", "Capacitores eletrolíticos diversos", "Genérico", "—",
     "Equivalente genérico", "Equivalente", "SMD/THT", 10, 0.80, ""),
    (10, "Diversos", "Conectores, jumpers e pequenos itens", "Genérico", "—",
     "Equivalente genérico", "Equivalente", "—", 1, 8.00, "Conjunto"),
    (11, "PCB", "PCB principal 4 camadas 300×220 mm, FR-4 Tg170, ENIG, 1,6 mm", "JLCPCB", "—",
     "PCBWay", "—", "—", 1, 210.00, "Rateio por placa, lote 20; a cotar"),
    (11, "SMT", "Montagem SMT (setup rateado + colocação)", "JLCPCB (peças do LCSC)", "—",
     "PCBWay", "—", "—", 1, 160.00, "A cotar"),
    (11, "THT", "Montagem THT manual (soquetes, BNC, conectores)", "Interna", "—",
     "Terceirizada", "—", "—", 1, 90.00, ""),
    (11, "Teste", "Teste funcional e burn-in (mão de obra)", "Interno", "—", "—", "—", "—", 1, 40.00, ""),
    (12, "Kit", "Kit de portadores de componentes (ver aba Portadores)", "—", "—", "—", "—", "—", 1, None,
     "Valor vem da aba Portadores"),
    (13, "PSU", "Adaptador AC/DC 24 V 1,5 A, certificado, SELV", "Mean Well", "GST36B24-P1J",
     "Outro adaptador 24 V ≥ 1,5 A, SELV, certificado (Inmetro), plugue 5,5×2,1 mm", "Equivalente", "Externo",
     1, 85.00, "Evitar adaptadores sem certificação"),
    (13, "Cabos 2 mm", "Cabo empilhável 2 mm (3 comprimentos, 5 cores)", "Genérico", "Cabo de silicone, plugue 2 mm empilhável",
     "Equivalente genérico", "Equivalente", "—", 30, 4.50, ""),
    (13, "Cabos BNC", "Cabo BNC–pino 2 mm", "Genérico", "RG58 com BNC macho e plugues 2 mm",
     "RG316 com BNC macho e plugues 2 mm", "Equivalente", "—", 4, 18.00, ""),
    (13, "Cabo BNC–BNC", "Cabo BNC–BNC 50 Ω, 1 m", "Genérico", "RG58 com BNC macho",
     "RG316 com BNC macho", "Equivalente", "—", 1, 15.00, ""),
    (13, "USB", "Cabo USB-C", "Genérico", "USB-A/USB-C de dados",
     "Equivalente genérico", "Equivalente", "—", 1, 10.00, ""),
    (14, "Moldura", "Moldura de alumínio dobrada e anodizada", "Serralheria a cotar", "—", "—", "—", "—", 1, 120.00, ""),
    (14, "Tampa", "Tampa de acrílico 3 mm cortada a laser", "Fornecedor a cotar", "—", "—", "—", "—", 1, 35.00,
     "Cobre área chaveada e DIPs de falha"),
    (14, "Pés", "Pé de borracha adesivo", "Genérico", "—", "Equivalente genérico", "Equivalente", "—", 4, 1.00, ""),
    (14, "Fixação", "Parafusos e espaçadores M3", "Genérico", "—", "Equivalente genérico", "Equivalente", "—", 1, 15.00,
     "Conjunto"),
    (14, "Knobs", "Knob para potenciômetros e encoder", "Genérico", "Knob de alumínio, eixo 6 mm",
     "Knob plástico, eixo 6 mm", "Equivalente", "—", 3, 4.00, ""),
    (14, "Organizador", "Organizador com espuma recortada para o kit", "Fornecedor a cotar", "—", "—", "—", "—", 1, 75.00, ""),
    (14, "Chave Allen", "Chave Allen de acesso do professor", "Genérico", "—", "Equivalente genérico", "Equivalente", "—",
     1, 3.00, ""),
]

# (código, tipo, componente recomendável, substituto, qtd no kit, custo do componente R$,
#  base: "S" simples | "CI")
PORTADORES = []
for v in ["100 Ω", "220 Ω", "470 Ω", "1 kΩ", "2,2 kΩ", "4,7 kΩ", "10 kΩ", "22 kΩ", "47 kΩ",
          "100 kΩ", "220 kΩ", "470 kΩ", "1 MΩ"]:
    PORTADORES.append(("R-" + v.replace(" ", "").replace(",", ""), "Resistor 1/4 W 1 %", v,
                       "Qualquer 1/4 W 1 %", 2, 0.10, "S"))
PORTADORES += [
    ("POT-10k", "Potenciômetro linear", "10 kΩ (WH148 B10K)", "Alpha 16 mm B10K", 2, 3.00, "S"),
    ("C-1n", "Capacitor cerâmico", "1 nF", "Poliéster 1 nF", 2, 0.40, "S"),
    ("C-10n", "Capacitor poliéster", "10 nF", "Cerâmico 10 nF / 50 V", 2, 0.40, "S"),
    ("C-100n", "Capacitor poliéster", "100 nF", "Cerâmico 100 nF / 50 V", 2, 0.40, "S"),
    ("C-1u", "Capacitor poliéster", "1 µF", "Cerâmico X7R 1 µF / 50 V", 2, 1.00, "S"),
    ("C-10u", "Capacitor eletrolítico 25 V", "10 µF", "Eletrolítico 10 µF / 35 V", 2, 0.50, "S"),
    ("C-100u", "Capacitor eletrolítico 25 V", "100 µF", "Eletrolítico 100 µF / 35 V", 2, 0.50, "S"),
    ("L-1m", "Indutor", "1 mH", "Indutor radial genérico 1 mH", 1, 2.50, "S"),
    ("L-10m", "Indutor", "10 mH", "Indutor radial genérico 10 mH", 1, 2.50, "S"),
    ("D-1N4148", "Diodo de sinal", "1N4148", "1N914", 4, 0.10, "S"),
    ("D-1N4007", "Diodo retificador", "1N4007", "1N4004", 4, 0.15, "S"),
    ("Z-5V1", "Diodo zener 0,5 W", "5,1 V (BZX55C5V1)", "1N5231B", 1, 0.20, "S"),
    ("Z-9V1", "Diodo zener 0,5 W", "9,1 V (BZX55C9V1)", "1N5239B", 1, 0.20, "S"),
    ("Q-BC547", "Transistor NPN", "BC547", "BC548", 2, 0.20, "S"),
    ("Q-BC557", "Transistor PNP", "BC557", "BC558", 2, 0.20, "S"),
    ("Q-BD139", "Transistor NPN potência", "BD139", "BD135", 1, 1.50, "S"),
    ("LED-R", "LED 5 mm", "vermelho", "LED 3 mm vermelho", 1, 0.20, "S"),
    ("LED-G", "LED 5 mm", "verde", "LED 3 mm verde", 1, 0.20, "S"),
    ("PONTE", "Ponte (jumper)", "curto", "—", 6, 0.00, "S"),
    ("CI-TL072", "Amp-op duplo JFET", "TL072", "TL082", 2, 2.50, "CI"),
    ("CI-LM358", "Amp-op duplo", "LM358", "LM2904", 1, 1.20, "CI"),
    ("CI-NE555", "Temporizador", "NE555", "LM555", 1, 1.00, "CI"),
    ("CI-LM317", "Regulador ajustável", "LM317", "LM317 de segunda fonte", 1, 2.50, "CI"),
]


def hdr(ws, row, headers, widths=None):
    for c, h in enumerate(headers, 1):
        cell = ws.cell(row=row, column=c, value=h)
        cell.font, cell.fill, cell.border = F_HDR, FILL_HDR, BOX
        cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
    if widths:
        for c, w in enumerate(widths, 1):
            ws.column_dimensions[get_column_letter(c)].width = w
    ws.row_dimensions[row].height = 30


def main():
    wb = Workbook()

    # ---------------- Premissas ----------------
    pr = wb.active
    pr.title = "Premissas"
    pr["A1"] = "Senoide SND-01 — Premissas da BOM estimada"
    pr["A1"].font = F_TITLE
    hdr(pr, 3, ["Premissa", "Valor", "Unidade", "Origem / nota"], [46, 14, 10, 70])
    premissas = [
        ("Data-base dos preços", "dez/2026", "—", "Estimativa de engenharia; nenhum item foi cotado ainda"),
        ("Tamanho do lote", 20, "un.", "Lote piloto (definido na proposta do projeto)"),
        ("Contingência sobre o custo", 0.10, "%", "Variação cambial, frete e perdas de montagem"),
        ("PCB do portador simples 19×38 mm (painelizada)", 1.50, "R$", "Estimativa"),
        ("Pino macho 2 mm (unidade)", 0.60, "R$", "Estimativa"),
        ("Capa de acrílico do portador", 0.80, "R$", "Estimativa"),
        ("PCB do portador de CI 38×38 mm", 3.00, "R$", "Estimativa"),
        ("Soquete DIP-8 torneado", 1.20, "R$", "Estimativa"),
        ("Desacoplamento do portador de CI (2× 100 nF)", 0.20, "R$", "Estimativa"),
        ("Custo base — portador simples", "=B7+2*B8+B9", "R$", "Fórmula: PCB + 2 pinos + capa"),
        ("Custo base — portador de CI", "=B10+4*B8+B9+B11+B12", "R$", "Fórmula: PCB + 4 pinos + capa + soquete + desacoplamento"),
    ]
    for i, (k, v, u, n) in enumerate(premissas, start=4):
        pr.cell(row=i, column=1, value=k).font = F_TXT
        c = pr.cell(row=i, column=2, value=v)
        is_formula = isinstance(v, str) and v.startswith("=")
        c.font = F_TXT if is_formula else F_INPUT
        if u == "R$":
            c.number_format = BRL
        elif u == "%":
            c.number_format = PCT
        if i in (5, 6):
            c.fill = FILL_KEY
        pr.cell(row=i, column=3, value=u).font = F_TXT
        pr.cell(row=i, column=4, value=n).font = F_NOTE
        for col in range(1, 5):
            pr.cell(row=i, column=col).border = BOX
    pr["A17"] = "Legenda: texto azul = entrada editável · fundo amarelo = premissa-chave · texto preto = fórmula · texto verde = vínculo com outra aba."
    pr["A17"].font = F_NOTE
    pr["A18"] = "Preços em R$ incluem frete e impostos de forma aproximada. Atualize a coluna Status da aba BOM para 'Cotado' ao receber cotações."
    pr["A18"].font = F_NOTE
    pr["A19"] = ("Compra: prefira peças disponíveis no AliExpress e no LCSC. Os preços valem para o recomendável. "
                 "Política e motivo de cada troca: hardware/selecao-de-componentes.md.")
    pr["A19"].font = F_NOTE
    hdr(pr, 21, ["Compatibilidade do substituto", "Significado"])
    pr.merge_cells(start_row=21, start_column=2, end_row=21, end_column=4)
    for i, (k, n) in enumerate(COMPATIBILIDADE, start=22):
        pr.cell(row=i, column=1, value=k).font = F_BOLD
        pr.cell(row=i, column=2, value=n).font = F_TXT
        pr.merge_cells(start_row=i, start_column=2, end_row=i, end_column=4)
        for col in range(1, 5):
            pr.cell(row=i, column=col).border = BOX

    # ---------------- Portadores ----------------
    po = wb.create_sheet("Portadores")
    po["A1"] = "Kit de portadores de componentes (por bancada)"
    po["A1"].font = F_TITLE
    hdr(po, 3, ["Código", "Tipo", "Componente (recomendável)", "Substituto", "Qtd no kit",
                "Custo do componente (R$)", "Custo base do portador (R$)", "Custo unitário (R$)", "Subtotal (R$)"],
        [14, 28, 22, 26, 11, 16, 16, 15, 15])
    r0 = 4
    for i, (cod, tipo, val, sub, q, cc, base) in enumerate(PORTADORES):
        r = r0 + i
        vals = [cod, tipo, val, sub, q, cc,
                "=Premissas!$B$13" if base == "S" else "=Premissas!$B$14",
                f"=F{r}+G{r}", f"=E{r}*H{r}"]
        for c, v in enumerate(vals, 1):
            cell = po.cell(row=r, column=c, value=v)
            cell.border = BOX
            cell.font = F_INPUT if c in (5, 6) else (F_LINK if c == 7 else F_TXT)
            if c >= 6:
                cell.number_format = BRL
    rl = r0 + len(PORTADORES) - 1
    rt = rl + 1
    po.cell(row=rt, column=1, value="TOTAL").font = F_BOLD
    po.cell(row=rt, column=5, value=f"=SUM(E{r0}:E{rl})").font = F_BOLD
    tot = po.cell(row=rt, column=9, value=f"=SUM(I{r0}:I{rl})")
    tot.font, tot.number_format = F_BOLD, BRL
    for c in range(1, 10):
        po.cell(row=rt, column=c).fill = FILL_TOT
        po.cell(row=rt, column=c).border = BOX
    po.freeze_panes = "A4"
    PORT_TOTAL = f"Portadores!$I${rt}"

    # ---------------- BOM ----------------
    bm = wb.create_sheet("BOM", 0)
    bm["A1"] = "Senoide SND-01 — Lista estimada de materiais (por bancada)"
    bm["A1"].font = F_TITLE
    bm["A2"] = ("Valores estimados (ver aba Premissas). Edite apenas as colunas Qtd e Preço unit. (texto azul). "
                "Compatibilidade do substituto: legenda na aba Premissas.")
    bm["A2"].font = F_NOTE
    hdr(bm, 3, ["Item", "Subsistema", "Ref.", "Descrição", "Fabricante (recomendável)", "PN recomendável",
                "Substituto", "Compatibilidade", "Encapsulamento", "Qtd/bancada", "Preço unit. (R$)",
                "Subtotal (R$)", "Status", "Observação"],
        [6, 28, 14, 50, 20, 24, 40, 16, 13, 11, 15, 15, 11, 44])
    b0 = 4
    for i, (si, ref, desc, fab, pn, sub, compat, enc, q, pu, obs) in enumerate(BOM):
        r = b0 + i
        price = f"={PORT_TOTAL}" if pu is None else pu
        vals = [i + 1, SUBSISTEMAS[si - 1], ref, desc, fab, pn, sub, compat, enc, q, price,
                f"=J{r}*K{r}", "Estimado", obs]
        for c, v in enumerate(vals, 1):
            cell = bm.cell(row=r, column=c, value=v)
            cell.border = BOX
            cell.font = F_TXT
            if c == 10:
                cell.font = F_INPUT
            if c == 11:
                cell.font = F_LINK if pu is None else F_INPUT
                cell.number_format = BRL
            if c == 12:
                cell.number_format = BRL
            if c == 14:
                cell.font = F_NOTE
    bl = b0 + len(BOM) - 1
    bt = bl + 1
    bm.cell(row=bt, column=4, value="TOTAL POR BANCADA (sem contingência)").font = F_BOLD
    t = bm.cell(row=bt, column=12, value=f"=SUM(L{b0}:L{bl})")
    t.font, t.number_format = F_BOLD, BRL
    for c in range(1, 15):
        bm.cell(row=bt, column=c).fill = FILL_TOT
        bm.cell(row=bt, column=c).border = BOX
    bm.freeze_panes = "E4"
    bm.auto_filter.ref = f"A3:N{bl}"
    bm["K3"].comment = Comment("Preços estimados em R$ (dez/2026), lote de 20, para o recomendável. Não são cotações.",
                               "Senoide")

    # ---------------- Resumo ----------------
    rs = wb.create_sheet("Resumo", 0)
    rs["A1"] = "Senoide SND-01 — Resumo de custos estimados"
    rs["A1"].font = F_TITLE
    rs["A3"], rs["B3"] = "Tamanho do lote (un.)", "=Premissas!B5"
    rs["A4"], rs["B4"] = "Contingência", "=Premissas!B6"
    for a in ("B3", "B4"):
        rs[a].font = F_LINK
    rs["B4"].number_format = PCT
    for a in ("A3", "A4"):
        rs[a].font = F_TXT
    hdr(rs, 6, ["Subsistema", "Nº de linhas na BOM", "Custo por bancada (R$)", "% do total"], [34, 18, 22, 12])
    s0 = 7
    for i, s in enumerate(SUBSISTEMAS):
        r = s0 + i
        rs.cell(row=r, column=1, value=s).font = F_TXT
        rs.cell(row=r, column=2, value=f"=COUNTIF(BOM!$B${b0}:$B${bl},A{r})").font = F_LINK
        c = rs.cell(row=r, column=3, value=f"=SUMIFS(BOM!$L${b0}:$L${bl},BOM!$B${b0}:$B${bl},A{r})")
        c.font, c.number_format = F_LINK, BRL
        p = rs.cell(row=r, column=4, value=f"=IF($C${s0 + len(SUBSISTEMAS)}=0,0,C{r}/$C${s0 + len(SUBSISTEMAS)})")
        p.font, p.number_format = F_TXT, PCT
        for col in range(1, 5):
            rs.cell(row=r, column=col).border = BOX
    sl = s0 + len(SUBSISTEMAS) - 1
    st = sl + 1
    rows = [
        (st, "Total por bancada", f"=SUM(C{s0}:C{sl})"),
        (st + 1, "Contingência", f"=C{st}*$B$4"),
        (st + 2, "Total por bancada com contingência", f"=C{st}+C{st + 1}"),
        (st + 3, "Total do lote com contingência", f"=C{st + 2}*$B$3"),
    ]
    for r, label, f in rows:
        rs.cell(row=r, column=1, value=label).font = F_BOLD
        c = rs.cell(row=r, column=3, value=f)
        c.font, c.number_format = F_BOLD, BRL
        for col in range(1, 5):
            rs.cell(row=r, column=col).fill = FILL_TOT
            rs.cell(row=r, column=col).border = BOX
    rs.cell(row=st, column=2, value=f"=SUM(B{s0}:B{sl})").font = F_BOLD
    rs.cell(row=st, column=4, value=f"=SUM(D{s0}:D{sl})").number_format = PCT
    rs.cell(row=st + 5, column=1, value="Conferência: total da aba BOM").font = F_NOTE
    chk = rs.cell(row=st + 5, column=3, value=f"=BOM!L{bt}")
    chk.font, chk.number_format = F_LINK, BRL
    rs.cell(row=st + 7, column=1,
            value="Para alterar quantidades e preços, edite a aba BOM (texto azul); lote e contingência ficam na aba Premissas.").font = F_NOTE

    wrap_cols = {"BOM": ("D", "G", "N"), "Portadores": ("D",)}
    for ws in wb.worksheets:
        ws.sheet_view.showGridLines = False
        for row in ws.iter_rows():
            for cell in row:
                if isinstance(cell, MergedCell):
                    continue
                if cell.alignment is None or not cell.alignment.wrap_text:
                    cell.alignment = Alignment(vertical="center",
                                               wrap_text=cell.column_letter in wrap_cols.get(ws.title, ()))

    OUT.parent.mkdir(parents=True, exist_ok=True)
    wb.save(OUT)
    print(f"OK: {OUT}")


if __name__ == "__main__":
    main()
