#!/usr/bin/env python3
"""Calcula os números do stackup de 4 camadas da placa-base do Senoide SND-01.

Fonte das tabelas das seções 3, 6 e 7 de hardware/stackup.md. Para mudar uma
premissa (stackup candidato, corrente, cobre), edite as constantes abaixo e rode
novamente
    python3 tools/calcular_stackup.py

O script compara os stackups padrão de 1,6 mm da JLCPCB e imprime, em Markdown:
  1. largura das linhas de 50 Ω e do par USB de 90 Ω em L1, indutância relativa
     do laço quente, diafonia entre trilhas vizinhas e resistência térmica de
     L1 a L2 através do pré-impregnado;
  2. largura mínima de trilha por corrente, por camada e peso de cobre;
  3. resistência de espalhamento no cobre em torno do OPA552 e dos LDOs, por
     peso do cobre interno, e resistência térmica das vias.

Modelos em forma fechada. São estimativas para comparar opções: a largura final
das linhas de impedância controlada vem da calculadora do fabricante.
  - Microstrip: Hammerstad–Jensen, com correção de espessura, sem máscara.
  - Par diferencial: Zdiff ≈ 2·Z0·(1 − 0,48·e^(−0,96·s/h)) (IPC-2141).
  - Diafonia: coeficiente ≈ 1 / (1 + (D/h)²), com D entre centros.
  - Corrente: IPC-2221 com ΔT = 10 °C (conservador nas camadas internas).
  - Espalhamento: condução radial no cobre, ln(r2/r1) / (2π·k·t).
Só usa a biblioteca padrão.
"""
import sys
from math import cosh, exp, log, pi, sqrt

# --- Stackups candidatos: JLCPCB, 4 camadas, 1,6 mm (consultado em 15/12/2026) ---
# (código, pré-impregnado, h L1–L2 em mm, εr do pré-impregnado, núcleo L2–L3 em mm)
STACKUPS = [
    ("JLC04161H-7628", "7628", 0.2104, 4.40, 1.065),
    ("JLC04161H-2116", "2116", 0.1164, 4.16, 1.265),
    ("JLC04161H-3313", "3313", 0.0994, 4.10, 1.265),
    ("JLC04161H-1080", "1080", 0.0764, 3.91, 1.265),
]
ER_NUCLEO = 4.6
T_EXT = 0.035          # cobre externo acabado, 1 oz (mm)
S_USB = 0.15           # folga do par USB (mm)
D_DIAFONIA = (0.5, 1.0)  # distância entre centros de trilhas vizinhas (mm)
K_FR4 = 0.3            # condutividade térmica do FR-4 (W/m·K) (c)
K_CU = 385.0           # condutividade térmica do cobre (W/m·K)

# Cobre interno acabado (mm). 0,5 oz é o valor publicado pela JLCPCB; 1 e 2 oz (c).
COBRE_INTERNO = [("0,5 oz (padrão JLCPCB)", 0.0152), ("1 oz", 0.030), ("2 oz (§5.1 atual)", 0.060)]

# --- Correntes de projeto (orçamento de potência) --------------------------
# (rede, corrente em A, camada prevista)
CORRENTES = [
    ("24 V de entrada (só na zona chaveada)", 1.42, "L1 e L3"),
    ("+6 V (saída do U4)", 0.75, "L1 e L3"),
    ("±15,5 V (saída de U2 e U3)", 0.61, "L1 e L3"),
    ("+5 V do aluno (limite do U9)", 0.60, "L3"),
    ("±12 V (ILIM)", 0.40, "L3"),
    ("OUT-PWR em curto (c)", 0.38, "L1"),
    ("V_aj (limite)", 0.20, "L3"),
]
DT = 10.0  # elevação de temperatura admitida na trilha (°C)

# --- Espalhamento térmico --------------------------------------------------
# (peça, potência em W, raio equivalente do terminal térmico em mm, raio da área de cobre em mm)
TERMICOS = [
    ("OPA552 (DDPAK-7)", 3.3, 5.0, 25.0),
    ("LT3045 / LT3094 (DFN-10)", 1.4, 1.5, 15.0),
]
VIA_FURO = 0.30        # mm
VIA_PAREDE = 0.020     # cobre na parede do furo (mm) (c)
ESPESSURA = 1.6        # mm

ETA0 = 376.73  # impedância do vácuo (Ω)


# --- Microstrip (Hammerstad–Jensen) ----------------------------------------
def _z01(u):
    f = 6 + (2 * pi - 6) * exp(-((30.666 / u) ** 0.7528))
    return ETA0 / (2 * pi) * log(f / u + sqrt(1 + (2 / u) ** 2))


def _eeff(u, er):
    a = 1 + log((u ** 4 + (u / 52) ** 2) / (u ** 4 + 0.432)) / 49 + log(1 + (u / 18.1) ** 3) / 18.7
    b = 0.564 * ((er - 0.9) / (er + 3)) ** 0.053
    return (er + 1) / 2 + (er - 1) / 2 * (1 + 10 / u) ** (-a * b)


def z_microstrip(w, h, er, t=T_EXT):
    u = w / h
    dw1 = t / pi * log(4 * exp(1) / sqrt((t / h) ** 2 + (1 / pi / (w / t + 1.1)) ** 2))
    dwr = 0.5 * (1 + 1 / cosh(sqrt(er - 1))) * dw1
    ur = u + dwr / h
    return _z01(ur) / sqrt(_eeff(ur, er))


def largura_para(z_alvo, h, er, zfun=z_microstrip):
    lo, hi = 0.01, 5.0
    for _ in range(80):
        mid = (lo + hi) / 2
        if zfun(mid, h, er) > z_alvo:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def z_diff(w, h, er, s=S_USB):
    return 2 * z_microstrip(w, h, er) * (1 - 0.48 * exp(-0.96 * s / h))


# --- IPC-2221 --------------------------------------------------------------
def largura_ipc(i, t_mm, externa):
    k = 0.048 if externa else 0.024
    area_mil2 = (i / (k * DT ** 0.44)) ** (1 / 0.725)
    return area_mil2 / (t_mm / 0.0254) * 0.0254  # mm


# --- Formatação ------------------------------------------------------------
def br(v, casas=2):
    return f"{v:.{casas}f}".replace(".", ",")


def tabela(cab, linhas, alinh):
    out = ["| " + " | ".join(cab) + " |", "|" + "|".join(alinh) + "|"]
    out += ["| " + " | ".join(l) + " |" for l in linhas]
    return "\n".join(out)


def secao_stackups():
    h_ref = STACKUPS[0][2]
    linhas = []
    for cod, pp, h, er, nucleo in STACKUPS:
        w50 = largura_para(50, h, er)
        wusb = largura_para(90, h, er, z_diff)
        diaf = [1 / (1 + (d / h) ** 2) for d in D_DIAFONIA]
        r_l1l2 = h * 1e-3 / (K_FR4 * 1e-4)  # K/W por cm²
        linhas.append([
            cod, f"{pp} · {br(h, 4)} · {br(er)}", br(nucleo, 3), br(w50), br(wusb),
            br(h / h_ref), " / ".join(f"{20 * log(c, 10):.0f}".replace("-", "−") for c in diaf),
            br(r_l1l2, 1),
        ])
    return tabela(
        ["Stackup", "Pré-impregnado L1–L2: tipo · h (mm) · εr", "Núcleo L2–L3 (mm)", "50 Ω: w (mm)",
         f"90 Ω dif., s = {br(S_USB)}: w (mm)", "Laço quente (rel. 7628)",
         f"Diafonia a {' / '.join(br(d, 1) for d in D_DIAFONIA)} mm (dB)", "L1→L2 em 1 cm² (K/W)"],
        linhas, ["---", "---", "---:", "---:", "---:", "---:", "---:", "---:"])


def secao_correntes():
    linhas = []
    for rede, i, camada in CORRENTES:
        ext = largura_ipc(i, T_EXT, True)
        ints = [largura_ipc(i, t, False) for _, t in COBRE_INTERNO]
        linhas.append([rede, br(i), camada, br(ext)] + [br(w) for w in ints])
    cab = ["Rede", "I (A)", "Camada", "L1/L4 1 oz (mm)"] + [f"L3 {n.split(' ')[0]} oz (mm)" for n, _ in COBRE_INTERNO]
    return tabela(cab, linhas, ["---", "---:", "---", "---:"] + ["---:"] * len(COBRE_INTERNO))


def secao_termica():
    linhas = []
    for nome_cu, t_int in COBRE_INTERNO:
        t_tot = 2 * T_EXT + 2 * t_int
        cel = [nome_cu, br(t_tot * 1000, 0)]
        for _, p, r1, r2 in TERMICOS:
            r = log(r2 / r1) / (2 * pi * K_CU * t_tot * 1e-3)
            cel += [br(r, 1), br(r * p, 1)]
        linhas.append(cel)
    cab = ["Cobre interno", "Cobre total (µm)"]
    for nome, p, r1, r2 in TERMICOS:
        cab += [f"{nome}: R espalh. {br(r1, 1)}→{br(r2, 0)} mm (K/W)", f"ΔT a {br(p, 1)} W (°C)"]
    out = tabela(cab, linhas, ["---", "---:"] + ["---:"] * (2 * len(TERMICOS)))
    r_via = ESPESSURA * 1e-3 / (K_CU * pi * VIA_FURO * 1e-3 * VIA_PAREDE * 1e-3)
    out += (f"\n\nVia de {br(VIA_FURO)} mm com {br(VIA_PAREDE * 1000, 0)} µm de parede, através de "
            f"{br(ESPESSURA, 1)} mm: {br(r_via, 0)} K/W cada; 16 vias em paralelo: {br(r_via / 16, 1)} K/W.")
    return out


def main():
    sys.stdout.reconfigure(encoding="utf-8")  # o console do Windows usa cp1252
    print("## Stackups candidatos (L1 sobre L2, sem máscara)\n")
    print(secao_stackups())
    print("\n## Largura mínima por corrente (IPC-2221, ΔT = 10 °C)\n")
    print(secao_correntes())
    print("\n## Espalhamento térmico no cobre\n")
    print(secao_termica())


if __name__ == "__main__":
    main()
