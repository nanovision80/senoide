#!/usr/bin/env python3
"""Gera hardware/floorplan-preliminar.svg — floorplan preliminar da placa-base do Senoide SND-01.

Fonte única da geometria do floorplan da etapa 0. Para mudar dimensões ou zonas,
edite as constantes abaixo e rode novamente
    python3 tools/gerar_floorplan.py
O script também imprime a área de cada zona e a verificação das distâncias
(regras da seção 9 do orçamento de ruído), que vão para as seções 2, 3 e 11 de
hardware/floorplan-preliminar.md.

Coordenadas em mm, com origem no canto frontal esquerdo da placa: X cresce para
a direita e Y cresce para o fundo. Retângulos são (x0, y0, x1, y1).
Só usa a biblioteca padrão.
"""
import sys
from math import hypot
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "hardware" / "floorplan-preliminar.svg"

# --- Placa -----------------------------------------------------------------
W, H = 350.0, 280.0  # dimensões propostas (FP1)
M = 8.0              # margem livre para a moldura e os furos de borda
P = 19.05            # passo da matriz
COLS, ROWS = 10, 7

# --- Matriz ----------------------------------------------------------------
MATRIZ = (98.0, 8.0, 308.0, 202.0)           # envelope: grade + trilhos + coordenadas
GX0, GY0 = 104.0, 33.0                        # canto frontal esquerdo da grade de nós
GX1, GY1 = GX0 + COLS * P, GY0 + ROWS * P     # 294,5 × 166,35
SOQ = P / 4                                   # 4 soquetes por nó, em quadrado de P/2 (c)

# (nome, y, cor, defasado de meio passo)
TRILHOS = [
    ("+12 V", GY1 + P / 2, "#D62828", False),
    ("+5 V", GY1 + P, "#F77F00", True),
    ("V_aj", GY1 + 1.5 * P, "#C9A100", False),
    ("GND", GY0 - P / 2, "#111111", False),
    ("−12 V", GY0 - P, "#1D4ED8", True),
]

# --- Zonas -----------------------------------------------------------------
IHM = (8.0, 8.0, 92.0, 88.0)          # OLED, encoder, teclas, RP2040, USB, calibrador
DDS = (8.0, 88.0, 92.0, 124.0)        # AD9833, filtro, MDAC, DAC, OPA2192, comparador
SAIDA = (8.0, 124.0, 92.0, 176.0)     # OPA552, 50 Ω, T1, OUT
LDO = (8.0, 176.0, 92.0, 222.0)       # U6–U10, LM317 + HS1, U12
CHAV = (8.0, 222.0, 120.0, 272.0)     # zona chaveada inteira
QUENTE = (8.0, 236.0, 76.0, 272.0)    # laços quentes + L1–L4 + D12–D15 + C de entrada
PI = (8.0, 222.0, 76.0, 236.0)        # saídas dos conversores e filtros π (fronteira)
ENTRADA = (80.0, 222.0, 120.0, 272.0) # J1, L9, F1, D1, U1 + Q1
FAIXA = (66.0, 124.0, 92.0, 222.0)    # faixa fora da tampa: OUT-PWR, OUT-ISO, knobs V e I
LEDS = (94.0, 204.0, 124.0, 220.0)    # LEDs dos trilhos, junto à entrada dos trilhos
MEDICAO = (314.0, 8.0, 342.0, 202.0)  # CH1–CH4
BLOCOS_Y = (208.0, 272.0)
BLOCOS_X0, BLOCOS_X1, BLOCOS_GAP = 126.0, 342.0, 6.0
BLOCOS_NOMES = [("A", "Retificador"), ("B", "BJT EC"), ("C", "Amp-op"), ("D", "Wien"), ("E", "Regulador")]

# Peças de referência (para as verificações e o desenho)
RP2040 = (20.0, 12.0, 44.0, 36.0)
OLED = (12.0, 42.0, 48.0, 76.0)
T1 = (20.0, 147.0, 50.0, 168.0)
OPA552 = (24.0, 127.0, 54.0, 144.0)  # inclui o cobre térmico

# Tampa de acrílico (polígono) e faixa opaca sobre as DIPs
TAMPA = [(8, 124), (66, 124), (66, 222), (120, 222), (120, 252), (342, 252), (342, 272), (8, 272)]
FAIXA_OPACA = (124.0, 253.0, 342.0, 271.0)

# Furos de fixação M3 (centros)
FUROS = [
    (4, 4), (175, 4), (346, 4), (4, 116), (346, 140), (4, 276), (175, 276), (346, 276),
    (GX0 + 3 * P, GY1 - 2 * P), (GX0 + 7 * P, GY1 - 2 * P),
    (GX0 + 3 * P, GY1 - 5 * P), (GX0 + 7 * P, GY1 - 5 * P),
    (52, 22), (112, 244), (211.8, 230), (300.6, 230),
]

LIMITE = 50.0  # mm, regra 1 da seção 9 do orçamento de ruído (c)

# --- Cores -----------------------------------------------------------------
COR = {
    "chav": ("#F8D7D3", "#C0392B"),
    "quente": ("#F1A9A0", "#C0392B"),
    "ldo": ("#FBE5C8", "#B9770E"),
    "ger": ("#D6E4F5", "#2E6DB4"),
    "ihm": ("#E8DAEF", "#7D3C98"),
    "med": ("#D5F0E0", "#1E8449"),
    "mat": ("#F7F7F5", "#666666"),
    "blk": ("#D1F2EB", "#148F77"),
    "faixa": ("#FFFFFF", "#888888"),
}

OX, OY = 22.0, 30.0  # deslocamento do desenho dentro do SVG (título e cotas)
VW, VH = W + 2 * OX, H + OY + 58.0


def blocos():
    n = len(BLOCOS_NOMES)
    larg = (BLOCOS_X1 - BLOCOS_X0 - (n - 1) * BLOCOS_GAP) / n
    out = []
    for i, (letra, nome) in enumerate(BLOCOS_NOMES):
        x0 = BLOCOS_X0 + i * (larg + BLOCOS_GAP)
        out.append((letra, nome, (x0, BLOCOS_Y[0], x0 + larg, BLOCOS_Y[1])))
    return out


def nos():
    """Centros dos nós, linha 1 no fundo (A1 no canto traseiro esquerdo)."""
    out = []
    for r in range(ROWS):
        for c in range(COLS):
            x = GX0 + P / 2 + c * P
            y = GY1 - P / 2 - r * P
            out.append((f"{'ABCDEFGHIJ'[c]}{r + 1}", x, y))
    return out


def soquetes():
    pts = []
    for _, x, y in nos():
        for dx in (-SOQ, SOQ):
            for dy in (-SOQ, SOQ):
                pts.append((x + dx, y + dy))
    for _, y, _, defasado in TRILHOS:
        for c in range(COLS):
            pts.append((GX0 + P / 2 + c * P + (P / 2 if defasado else 0), y))
    return pts


def dist_ret(a, b):
    dx = max(b[0] - a[2], a[0] - b[2], 0.0)
    dy = max(b[1] - a[3], a[1] - b[3], 0.0)
    return hypot(dx, dy)


def dist_pt(p, r):
    dx = max(r[0] - p[0], p[0] - r[2], 0.0)
    dy = max(r[1] - p[1], p[1] - r[3], 0.0)
    return hypot(dx, dy)


def area(r):
    return (r[2] - r[0]) * (r[3] - r[1])


def area_poligono(pts):
    s = 0.0
    for (x0, y0), (x1, y1) in zip(pts, pts[1:] + pts[:1]):
        s += x0 * y1 - x1 * y0
    return abs(s) / 2


# --- SVG -------------------------------------------------------------------
def sx(x):
    return OX + x


def sy(y):
    return OY + (H - y)


def f(v):
    return f"{v:.2f}".rstrip("0").rstrip(".")


class Svg:
    def __init__(self):
        self.el = []

    def add(self, s):
        self.el.append(s)

    def ret(self, r, fill="none", stroke="#333", sw=0.4, dash=None, rx=0, op=None):
        x0, y0, x1, y1 = r
        extra = f' stroke-dasharray="{dash}"' if dash else ""
        extra += f' fill-opacity="{op}"' if op is not None else ""
        extra += f' rx="{rx}"' if rx else ""
        self.add(f'<rect x="{f(sx(x0))}" y="{f(sy(y1))}" width="{f(x1 - x0)}" height="{f(y1 - y0)}" '
                 f'fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{extra}/>')

    def circ(self, x, y, r, fill="none", stroke="#333", sw=0.3):
        self.add(f'<circle cx="{f(sx(x))}" cy="{f(sy(y))}" r="{f(r)}" fill="{fill}" stroke="{stroke}" '
                 f'stroke-width="{sw}"/>')

    def linha(self, x0, y0, x1, y1, stroke="#333", sw=0.3, dash=None):
        extra = f' stroke-dasharray="{dash}"' if dash else ""
        self.add(f'<line x1="{f(sx(x0))}" y1="{f(sy(y0))}" x2="{f(sx(x1))}" y2="{f(sy(y1))}" '
                 f'stroke="{stroke}" stroke-width="{sw}"{extra}/>')

    def texto(self, x, y, s, tam=3.0, cor="#222", peso="normal", anc="start", abs_=False):
        px, py = (x, y) if abs_ else (sx(x), sy(y))
        s = s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
        self.add(f'<text x="{f(px)}" y="{f(py)}" font-size="{f(tam)}" fill="{cor}" font-weight="{peso}" '
                 f'text-anchor="{anc}">{s}</text>')

    def linhas(self, x, y, itens, tam=2.6, cor="#333", passo=None):
        passo = passo or tam * 1.3
        for i, s in enumerate(itens):
            self.texto(x, y - i * passo, s, tam=tam, cor=cor)

    def poligono(self, pts, fill="none", stroke="#333", sw=0.5, dash=None, op=None):
        d = " ".join(f"{f(sx(x))},{f(sy(y))}" for x, y in pts)
        extra = f' stroke-dasharray="{dash}"' if dash else ""
        extra += f' fill-opacity="{op}"' if op is not None else ""
        self.add(f'<polygon points="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{extra}/>')

    def caminho(self, d, fill="none", stroke="#333", sw=0.4, dash=None):
        extra = f' stroke-dasharray="{dash}"' if dash else ""
        self.add(f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{extra}/>')

    def render(self):
        cab = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {f(VW)} {f(VH)}" '
               f'width="{f(VW * 3)}" height="{f(VH * 3)}" font-family="Arial, Helvetica, sans-serif">')
        return "\n".join(['<?xml version="1.0" encoding="UTF-8"?>', cab, *self.el, "</svg>", ""])


def zona(svg, r, cat, titulo, itens=(), tam_t=3.4):
    fill, stroke = COR[cat]
    svg.ret(r, fill=fill, stroke=stroke, sw=0.5)
    svg.texto(r[0] + 2, r[3] - 4.6, titulo, tam=tam_t, cor=stroke, peso="bold")
    svg.linhas(r[0] + 2, r[3] - 4.6 - tam_t * 1.25, list(itens), tam=2.5)


def bnc(svg, x, y, lado, rotulo):
    """BNC de ângulo reto na borda; (x, y) é o centro na borda da placa."""
    if lado == "esq":
        svg.ret((x, y - 7.25, x + 16, y + 7.25), fill="#E5E7EB", stroke="#374151", sw=0.4)
        svg.ret((x - 6, y - 4.5, x, y + 4.5), fill="#9CA3AF", stroke="#374151", sw=0.4)
        svg.texto(x + 8, y - 1, rotulo, tam=2.5, anc="middle", peso="bold")
    else:
        svg.ret((x - 16, y - 7.25, x, y + 7.25), fill="#E5E7EB", stroke="#374151", sw=0.4)
        svg.ret((x, y - 4.5, x + 6, y + 4.5), fill="#9CA3AF", stroke="#374151", sw=0.4)
        svg.texto(x - 8, y - 1, rotulo, tam=2.5, anc="middle", peso="bold")


def soquete(svg, x, y, rotulo=None, cor="#333", lado="esq"):
    svg.circ(x, y, 3.2, fill="#FFFFFF", stroke=cor, sw=0.6)
    svg.circ(x, y, 1.0, fill=cor, stroke=cor, sw=0.2)
    if rotulo:
        if lado == "esq":
            svg.texto(x - 4.4, y - 0.9, rotulo, tam=2.3, anc="end")
        else:
            svg.texto(x + 4.4, y - 0.9, rotulo, tam=2.3)


def knob(svg, x, y, rotulo):
    svg.circ(x, y, 9, fill="#F3F4F6", stroke="#374151", sw=0.5)
    svg.circ(x, y, 3, fill="#9CA3AF", stroke="#374151", sw=0.3)
    svg.texto(x, y + 4.2, rotulo, tam=2.6, anc="middle", peso="bold")


def tp(svg, x, y, terra=False):
    cor = "#111" if terra else "#D62828"
    svg.ret((x - 1.3, y - 1.3, x + 1.3, y + 1.3), fill=cor, stroke=cor, sw=0.2)


def limite_canto(r, d):
    """Pontos do limite de distância d em torno de r, recortado à placa.

    Vale para r no canto traseiro esquerdo: o limite sai da borda esquerda, contorna
    o canto frontal direito de r por um arco de raio d e sobe até o fundo da placa.
    Devolve (contorno aberto, região fechada) como comandos de caminho SVG.
    """
    x0, y0, x1, y1 = r
    linha = (f"M {f(sx(0))} {f(sy(y0 - d))} L {f(sx(x1))} {f(sy(y0 - d))} "
             f"A {f(d)} {f(d)} 0 0 0 {f(sx(x1 + d))} {f(sy(y0))} L {f(sx(x1 + d))} {f(sy(H))}")
    regiao = linha + f" L {f(sx(0))} {f(sy(H))} Z"
    return linha, regiao


def desenhar():
    svg = Svg()
    svg.add(f'<rect x="0" y="0" width="{f(VW)}" height="{f(VH)}" fill="#FFFFFF"/>')

    # Título e cotas
    svg.texto(OX, 9, "Senoide SND-01 — floorplan preliminar da placa-base (etapa 0)", tam=5.2, peso="bold",
              abs_=True)
    svg.texto(OX, 15.5, f"Vista superior, escala em mm · placa {f(W)} × {f(H)} mm · FUNDO em cima, FRENTE "
                        "(lado do aluno) embaixo", tam=3.0, cor="#555", abs_=True)
    svg.linha(0, H + 6, W, H + 6, stroke="#555", sw=0.3)
    svg.texto(W / 2, H + 7.5, f"{f(W)} mm", tam=3.0, anc="middle", cor="#555")
    svg.add(f'<text x="{f(OX - 9)}" y="{f(sy(H / 2))}" font-size="3" fill="#555" text-anchor="middle" '
            f'transform="rotate(-90 {f(OX - 9)} {f(sy(H / 2))})">{f(H)} mm</text>')
    svg.linha(-6, 0, -6, H, stroke="#555", sw=0.3)

    # Placa e margem
    svg.ret((0, 0, W, H), fill="#FBFBF8", stroke="#1F2937", sw=0.9, rx=3)
    svg.ret((M, M, W - M, H - M), stroke="#BBBBBB", sw=0.3, dash="2,2")

    # Limite de 50 mm em torno dos laços quentes
    linha, regiao = limite_canto(QUENTE, LIMITE)
    svg.add(f'<path d="{regiao}" fill="#C0392B" fill-opacity="0.05" stroke="none"/>')
    svg.caminho(linha, stroke="#C0392B", sw=0.5, dash="3,2")

    # Zonas da coluna esquerda
    zona(svg, IHM, "ihm", "IHM + digital", [])
    zona(svg, DDS, "ger", "Gerador: cadeia de sinal",
         ["AD9833 → filtro 7ª ordem → MDAC", "→ offset (OPA2192) · comparador"])
    zona(svg, SAIDA, "ger", "Gerador: saída", [])
    zona(svg, LDO, "ldo", "Fronteira: LDOs", ["U6 LT3045 · U7 LT3094", "U8, U9, U10 · LM317 + HS1"])
    zona(svg, CHAV, "chav", "", [])
    svg.ret(QUENTE, fill=COR["quente"][0], stroke=COR["quente"][1], sw=0.5)
    svg.ret(PI, fill="#FADBD8", stroke=COR["chav"][1], sw=0.3, dash="1.5,1")
    svg.texto(PI[0] + 2, PI[1] + 4.6, "Saídas + filtros π (L5–L8, C_d) → LDOs", tam=2.5, cor="#7B241C")
    svg.texto(QUENTE[0] + 2, QUENTE[3] - 4.6, "Zona chaveada: U2–U5 (TPS54360)", tam=3.0, cor="#7B241C",
              peso="bold")
    svg.texto(QUENTE[0] + 2, QUENTE[3] - 8.4, "laços quentes, D12–D15 · X2 + U25", tam=2.5, cor="#7B241C")
    for i in range(4):
        x0 = 10 + i * 16.5
        svg.ret((x0, 240, x0 + 12, 252), fill="#E6B0AA", stroke="#7B241C", sw=0.4, rx=1.5)
        svg.texto(x0 + 6, 245, f"L{i + 1}", tam=2.4, anc="middle", cor="#7B241C")
    svg.ret(ENTRADA, fill="#F5CBA7", stroke=COR["chav"][1], sw=0.3, dash="1.5,1")
    svg.linhas(ENTRADA[0] + 2, ENTRADA[3] - 13, ["Entrada", "L9, F1, D1", "U1 + Q1"], tam=2.5, cor="#7B241C")

    # Peças da coluna esquerda
    svg.ret(OLED, fill="#1F2937", stroke="#111", sw=0.4, rx=1)
    svg.ret((OLED[0] + 3, OLED[1] + 9, OLED[2] - 3, OLED[3] - 6), fill="#0EA5E9", stroke="none", op=0.35)
    svg.texto((OLED[0] + OLED[2]) / 2, OLED[1] + 3.5, "OLED 1,3\"", tam=2.6, cor="#FFFFFF", anc="middle")
    svg.ret(RP2040, fill="#FFFFFF", stroke=COR["ihm"][1], sw=0.4, dash="1.5,1")
    svg.texto(32, 25, "RP2040", tam=2.6, anc="middle", cor=COR["ihm"][1])
    svg.texto(32, 21, "flash, Y1, SWD", tam=2.2, anc="middle", cor=COR["ihm"][1])
    knob(svg, 64, 70, "ENC")
    for i, s in enumerate(["~", "▲", "on"]):
        x = 56 + i * 12
        svg.ret((x - 3, 47, x + 3, 53), fill="#FFFFFF", stroke="#374151", sw=0.4, rx=0.8)
        svg.texto(x, 43.2, s, tam=2.4, anc="middle")
    tp(svg, 76, 18)
    tp(svg, 81, 18, terra=True)
    for k, s in enumerate(["DDS", "FILTRO"]):
        tp(svg, 80, 104 - k * 6)
        svg.texto(77.5, 103.1 - k * 6, s, tam=2.0, anc="end", cor="#1B3F6B")
    tp(svg, 86, 101, terra=True)
    svg.texto(78.5, 21.5, "CAL", tam=2.4, anc="middle", peso="bold")
    svg.ret(OPA552, fill="#B8C9E0", stroke=COR["ger"][1], sw=0.4)
    svg.texto(39, 134.5, "OPA552 + cobre", tam=2.5, anc="middle", cor="#1B3F6B")
    svg.ret(T1, fill="#C7CED6", stroke="#4B5563", sw=0.4)
    svg.texto(35, 156.5, "T1 (OUT-ISO)", tam=2.5, anc="middle")
    svg.ret((56, 132, 64, 139), fill="#FFFFFF", stroke=COR["ger"][1], sw=0.3)
    svg.texto(60, 134.3, "50 Ω", tam=2.0, anc="middle", cor="#1B3F6B")
    svg.ret((20, 186, 40, 206), fill="#D5D8DC", stroke="#4B5563", sw=0.4)
    svg.texto(30, 194.5, "HS1", tam=2.5, anc="middle")

    # Faixa fora da tampa: saídas do gerador e knobs da fonte ajustável
    svg.ret(FAIXA, fill="#FFFFFF", stroke="#888", sw=0.3, dash="1.5,1")
    for i, s in enumerate(["PWR", "GND", "A", "CT", "B"]):
        y = 168 - i * 9.5
        soquete(svg, 86, y, s, cor="#111" if s == "GND" else "#2E6DB4")
    svg.texto(79, 172.4, "OUT", tam=2.3, anc="middle", cor="#2E6DB4", peso="bold")
    svg.texto(80, 125.2, "ISO", tam=2.3, anc="middle", cor="#2E6DB4", peso="bold")
    knob(svg, 79, 211, "V")
    knob(svg, 79, 188, "I")

    # LEDs dos trilhos
    svg.ret(LEDS, fill="#FFFFFF", stroke="#888", sw=0.3, dash="1.5,1")
    for i, (_, _, cor, _) in enumerate([TRILHOS[0], TRILHOS[4], TRILHOS[1], TRILHOS[2]]):
        svg.circ(99 + i * 6.5, 214, 1.6, fill=cor, stroke="#333", sw=0.2)
    svg.texto(109, 207.5, "LEDs dos trilhos", tam=2.2, anc="middle")

    # Conectores de borda
    bnc(svg, 0, 96, "esq", "SYNC")
    bnc(svg, 0, 136, "esq", "OUT")
    svg.ret((-3, 21, 9, 31), fill="#E5E7EB", stroke="#374151", sw=0.4, rx=1.5)
    svg.texto(4, 16.5, "USB-C", tam=2.3, anc="middle")
    svg.ret((96, 266, 108, 283), fill="#E5E7EB", stroke="#374151", sw=0.4)
    svg.texto(102, 262.5, "J1 24 V", tam=2.3, anc="middle", peso="bold")
    svg.ret((110, 272, 120, 283), fill="#FFFFFF", stroke="#374151", sw=0.4)
    svg.texto(115, 268.5, "SW1", tam=2.3, anc="middle")

    # Matriz
    zona(svg, MATRIZ, "mat", "", [])
    for nome, y, cor, defasado in TRILHOS:
        xs = [GX0 + P / 2 + c * P + (P / 2 if defasado else 0) for c in range(COLS)]
        svg.linha(xs[0], y, xs[-1], y, stroke=cor, sw=0.8)
        for x in xs:
            svg.circ(x, y, 1.7, fill="#FFFFFF", stroke=cor, sw=0.7)
        svg.texto(MATRIZ[0] + 1.2, y - 0.9, nome, tam=2.3, cor=cor, peso="bold")
    svg.ret((GX0, GY0, GX1, GY1), stroke="#999", sw=0.3)
    for i in range(1, COLS):
        svg.linha(GX0 + i * P, GY0, GX0 + i * P, GY1, stroke="#E2E2E2", sw=0.2)
    for i in range(1, ROWS):
        svg.linha(GX0, GY0 + i * P, GX1, GY0 + i * P, stroke="#E2E2E2", sw=0.2)
    for nome, x, y in nos():
        for dx in (-SOQ, SOQ):
            for dy in (-SOQ, SOQ):
                svg.circ(x + dx, y + dy, 1.1, fill="#D4AF37", stroke="#8D6E1F", sw=0.2)
    for c in range(COLS):
        svg.texto(GX0 + P / 2 + c * P, GY1 + 1.2, "ABCDEFGHIJ"[c], tam=2.4, anc="middle", cor="#555")
    for r in range(ROWS):
        svg.texto(GX0 - 3, GY1 - P / 2 - r * P - 0.9, str(r + 1), tam=2.4, anc="middle", cor="#555")
    cx, cy = (GX0 + GX1) / 2, (GY0 + GY1) / 2
    svg.ret((cx - 36, cy - 5.5, cx + 36, cy + 6.5), fill="#FFFFFF", stroke="#999", sw=0.3, rx=2, op=0.92)
    svg.texto(cx, cy + 1.3, "Matriz 10 × 7 nós · passo 19,05 mm", tam=3.4, anc="middle", peso="bold", cor="#444")
    svg.texto(cx, cy - 3.2, "4 soquetes de 2 mm por nó · A1 no fundo à esquerda", tam=2.4, anc="middle",
              cor="#555")
    # TPs dos trilhos na ponta direita
    for _, y, _, _ in TRILHOS:
        tp(svg, 302.5, y, terra=False)
    tp(svg, 302.5, GY1 + 0.25 * P, terra=True)
    tp(svg, 302.5, GY0 - 0.25 * P, terra=True)

    # Medição
    zona(svg, MEDICAO, "med", "Medição", [], tam_t=2.8)
    for i, y in enumerate([160, 120, 80, 40]):
        bnc(svg, W, y, "dir", f"CH{i + 1}")
        soquete(svg, 320, y, None, cor="#1E8449")
        svg.texto(320, y + 5, f"CH{i + 1}", tam=2.2, anc="middle", cor="#1E8449")

    # Blocos A–E
    for letra, nome, r in blocos():
        zona(svg, r, "blk", "", [])
        svg.texto(r[0] + 2.5, r[3] - 31, letra, tam=9, cor=COR["blk"][1], peso="bold")
        svg.texto(r[0] + 10.5, r[3] - 31, nome, tam=2.6, cor="#0E6251")
        svg.ret((r[0] + 3, r[1] + 14, r[2] - 3, r[1] + 25), fill="#FFFFFF", stroke="#7FB3A6", sw=0.3,
                dash="1,1")
        svg.texto((r[0] + r[2]) / 2, r[1] + 18.8, "esquema serigrafado", tam=2.0, anc="middle", cor="#5D8C80")
        for k in range(3):
            tp(svg, r[0] + 6 + k * 7, r[1] + 9)
        tp(svg, r[0] + 6, r[1] + 4.5, terra=True)
        soquete(svg, r[2] - 7, r[1] + 7, None, cor="#148F77")
        svg.ret(((r[0] + r[2]) / 2 - 6, 256, (r[0] + r[2]) / 2 + 6, 268), fill="#E74C3C", stroke="#922B21",
                sw=0.3)
    svg.texto(BLOCOS_X0 + 1, BLOCOS_Y[0] - 3.2, "Blocos fixos A–E (DIPs de falha no fundo, sob a faixa opaca)",
              tam=2.5, cor="#0E6251")

    # Tampa e faixa opaca
    svg.ret(FAIXA_OPACA, fill="#1F2937", stroke="none", op=0.55)
    svg.texto((FAIXA_OPACA[0] + FAIXA_OPACA[2]) / 2, 260.5, "faixa opaca sobre as DIPs", tam=2.6,
              cor="#FFFFFF", anc="middle", peso="bold")
    svg.poligono(TAMPA, stroke="#111", sw=0.9, dash="4,1.5,1,1.5")

    # Furos
    for x, y in FUROS:
        svg.circ(x, y, 1.6, fill="#FFFFFF", stroke="#111", sw=0.4)
        svg.circ(x, y, 3.0, stroke="#999", sw=0.25)

    # Legenda
    ly = H + 15.0
    itens = [
        ("chav", "Zona chaveada"), ("quente", "Laços quentes + indutores"), ("ldo", "Fronteira (LDOs)"),
        ("ger", "Gerador"), ("ihm", "IHM + digital"), ("med", "Medição"), ("blk", "Blocos A–E"),
        ("mat", "Matriz"),
    ]
    for i, (cat, s) in enumerate(itens):
        col, lin = i % 4, i // 4
        x0 = col * 88.0
        yy = ly + lin * 7.5
        svg.add(f'<rect x="{f(sx(x0))}" y="{f(OY + yy)}" width="6" height="4.5" fill="{COR[cat][0]}" '
                f'stroke="{COR[cat][1]}" stroke-width="0.4"/>')
        svg.texto(sx(x0) + 8, OY + yy + 3.7, s, tam=3.0, abs_=True)
    ly2 = ly + 16
    leg = [
        ("tampa", "Contorno da tampa de acrílico"), ("limite", "Limite de 50 mm dos laços quentes"),
        ("opaco", "Faixa opaca (DIPs)"), ("furo", "Furo M3 de fixação"),
    ]
    for i, (k, s) in enumerate(leg):
        x0 = sx(i * 88.0)
        y0 = OY + ly2
        if k == "tampa":
            svg.add(f'<line x1="{f(x0)}" y1="{f(y0 + 2.2)}" x2="{f(x0 + 6)}" y2="{f(y0 + 2.2)}" stroke="#111" '
                    f'stroke-width="0.9" stroke-dasharray="4,1.5,1,1.5"/>')
        elif k == "limite":
            svg.add(f'<line x1="{f(x0)}" y1="{f(y0 + 2.2)}" x2="{f(x0 + 6)}" y2="{f(y0 + 2.2)}" '
                    f'stroke="#C0392B" stroke-width="0.5" stroke-dasharray="3,2"/>')
        elif k == "opaco":
            svg.add(f'<rect x="{f(x0)}" y="{f(y0)}" width="6" height="4.5" fill="#1F2937" fill-opacity="0.55"/>')
        else:
            svg.add(f'<circle cx="{f(x0 + 3)}" cy="{f(y0 + 2.2)}" r="1.6" fill="#FFFFFF" stroke="#111" '
                    f'stroke-width="0.4"/>')
        svg.texto(x0 + 8, y0 + 3.7, s, tam=3.0, abs_=True)
    svg.texto(OX, OY + ly2 + 12, "Vermelho: TP de sinal · preto: TPG · círculos coloridos: soquetes isolados dos "
                                 "trilhos · círculos dourados: soquetes dos nós. Valores estimados (c).",
              tam=2.7, cor="#555", abs_=True)
    return svg.render()


def verificar():
    sq = soquetes()
    linhas = []

    def mais_proximo(r):
        return min(dist_pt(p, r) for p in sq)

    blk = {letra: r for letra, _, r in blocos()}
    checks = [
        ("Laços quentes → soquete mais próximo da matriz (nós e trilhos)", mais_proximo(QUENTE), "≥ 50"),
        ("Laços quentes → cadeia de sinal do gerador", dist_ret(QUENTE, DDS), "≥ 50"),
        ("Laços quentes → estágio de saída do gerador", dist_ret(QUENTE, SAIDA), "≥ 50"),
        ("Laços quentes → bloco A", dist_ret(QUENTE, blk["A"]), "≥ 50"),
        ("Laços quentes → bloco B (sinal de mV)", dist_ret(QUENTE, blk["B"]), "≥ 50"),
        ("Laços quentes → coluna de medição", dist_ret(QUENTE, MEDICAO), "—"),
        ("Entrada de 24 V (L9) → soquete mais próximo da matriz", mais_proximo(ENTRADA), "—"),
        ("RP2040 → soquete mais próximo da matriz", mais_proximo(RP2040), "≥ 50 (proposto)"),
        ("Módulo OLED → soquete mais próximo da matriz", mais_proximo(OLED), "≥ 50 (proposto)"),
        ("T1 → soquete mais próximo da matriz", mais_proximo(T1), "≥ 40 (proposto)"),
        ("Coluna de medição → zona do gerador e IHM", min(dist_ret(MEDICAO, z) for z in (IHM, DDS, SAIDA)), "—"),
    ]
    linhas.append("| Verificação | Distância (mm) | Alvo (mm) |")
    linhas.append("|---|---:|---|")
    for nome, d, alvo in checks:
        linhas.append(f"| {nome} | {d:.0f} | {alvo} |".replace(".", ","))

    linhas.append("")
    linhas.append("| Zona | Retângulo (mm) | Área (mm²) |")
    linhas.append("|---|---|---:|")
    zonas = [
        ("Matriz + trilhos", MATRIZ), ("IHM + digital", IHM), ("Cadeia de sinal do gerador", DDS),
        ("Estágio de saída do gerador", SAIDA), ("Fronteira (LDOs)", LDO), ("Zona chaveada + entrada", CHAV),
        ("Medição", MEDICAO), ("Blocos A–E (cada)", blocos()[0][2]),
    ]
    for nome, r in zonas:
        dim = f"{r[2] - r[0]:g} × {r[3] - r[1]:g}".replace(".", ",")
        a = f"{area(r):,.0f}".replace(",", ".")
        linhas.append(f"| {nome} | {dim} | {a} |")
    linhas.append("")
    linhas.append(f"Tampa: {area_poligono(TAMPA):,.0f} mm²".replace(",", "."))
    linhas.append(f"Placa: {W * H:,.0f} mm²; área útil dentro da margem: {(W - 2 * M) * (H - 2 * M):,.0f} mm²"
                  .replace(",", "."))
    return "\n".join(linhas)


def main():
    sys.stdout.reconfigure(encoding="utf-8")  # o console do Windows usa cp1252
    OUT.write_text(desenhar(), encoding="utf-8", newline="\n")
    print(f"OK: {OUT.relative_to(ROOT)}")
    print()
    print(verificar())


if __name__ == "__main__":
    main()
