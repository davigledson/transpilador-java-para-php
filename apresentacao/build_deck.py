#!/usr/bin/env python3
"""Gera o deck PPTX e prévias PNG da apresentação.

Requer python-pptx e Pillow:
    .venv/bin/pip install python-pptx Pillow
    .venv/bin/python apresentacao/build_deck.py
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_CONNECTOR, MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt

ROOT = Path(__file__).resolve().parent
OUT_PPTX = ROOT / "Transpilador-Java-PHP.pptx"
OUT_PREVIEW = ROOT / "preview"

# ---------------------------------------------------------------------------
# Paleta e fontes
# ---------------------------------------------------------------------------

INK = "0E1B3A"
MUTED = "3C4860"
JAVA = "F89820"
JAVA_DARK = "B45309"
JAVA_SOFT = "FFF3E3"
PHP = "777BB4"
PHP_DARK = "4F5B93"
PHP_SOFT = "EFEFFA"
NEUTRAL_SOFT = "F5F7FB"
GREEN = "15803D"
GREEN_SOFT = "E9F8EF"
YELLOW = "F4B740"
RED = "C2413A"
CODE_BG = "0B1020"
CODE_TOP = "151B2E"
CODE_TEXT = "EDF2FA"
CODE_COMMENT = "A9B7D3"
CODE_KEY = "86B4FF"
CODE_STR = "93E39B"
CODE_NUM = "FFC857"
BORDER = "DDE3EC"
WHITE = "FFFFFF"

HEAD_FONT = "Trebuchet MS"
BODY_FONT = "Calibri"
CODE_FONT = "Consolas"

JAVA_KEYS = {
    "public", "private", "protected", "static", "final", "abstract", "class",
    "interface", "record", "sealed", "non-sealed", "permits", "extends",
    "implements", "new", "return", "if", "else", "for", "while", "do",
    "switch", "case", "default", "when", "null", "true", "false", "void",
    "int", "double", "boolean", "char", "String", "var", "try", "catch",
    "finally", "throw", "throws", "package", "import", "this", "super",
}
PHP_KEYS = {
    "class", "interface", "function", "public", "private", "protected",
    "static", "return", "new", "if", "else", "foreach", "as", "try",
    "catch", "finally", "throw", "namespace", "use", "readonly", "final",
}


def hex_rgb(value: str) -> RGBColor:
    value = value.lstrip("#")
    return RGBColor(int(value[0:2], 16), int(value[2:4], 16), int(value[4:6], 16))


# ---------------------------------------------------------------------------
# Elementos de slide
# ---------------------------------------------------------------------------


@dataclass
class Rect:
    x: float
    y: float
    w: float
    h: float
    fill: str | None = WHITE
    line: str | None = None
    lw: float = 1.0
    radius: float = 0.0


@dataclass
class Text:
    x: float
    y: float
    w: float
    h: float
    text: str
    size: float = 18
    color: str = INK
    bold: bool = False
    italic: bool = False
    font: str = BODY_FONT
    align: str = "left"
    valign: str = "top"
    spacing: float = 1.0
    margin: float = 0.0


@dataclass
class Code:
    x: float
    y: float
    w: float
    h: float
    lines: list[str]
    title: str = ""
    lang: str = "java"
    size: float = 12.0
    title_color: str = "AFC0E8"


@dataclass
class Arrow:
    x: float
    y: float
    w: float
    h: float
    color: str = "98A4B8"


@dataclass
class Line:
    x1: float
    y1: float
    x2: float
    y2: float
    color: str = BORDER
    lw: float = 1.0


@dataclass
class Slide:
    bg: str = WHITE
    elements: list[object] = field(default_factory=list)
    notes: str = ""


# ---------------------------------------------------------------------------
# Atalhos de composição
# ---------------------------------------------------------------------------


def box(x, y, w, h, fill=WHITE, line=None, lw=1.0, radius=0.02):
    return Rect(x, y, w, h, fill, line, lw, radius)


def text(x, y, w, h, value, **kwargs):
    return Text(x, y, w, h, value, **kwargs)


def code(x, y, w, h, lines, **kwargs):
    return Code(x, y, w, h, lines, **kwargs)


def chip(x, y, w, h, label, fill=JAVA_SOFT, color=JAVA_DARK, size=10.5, bold=True):
    return [
        box(x, y, w, h, fill=fill, line=None, radius=0.02),
        text(x + 0.08, y, w - 0.16, h, label, size=size, color=color, bold=bold,
             align="center", valign="middle", font=CODE_FONT),
    ]


def header(slide: Slide, title: str, subtitle: str | None = None, number: int | None = None):
    slide.elements.append(Rect(0, 0, 6.667, 0.07, JAVA, None, radius=0.0))
    slide.elements.append(Rect(6.667, 0, 6.667, 0.07, PHP, None, radius=0.0))
    slide.elements.append(text(0.75, 0.48, 11.8, 0.55, title, size=31, bold=True,
                               color=INK, font=HEAD_FONT))
    if subtitle:
        slide.elements.append(text(0.75, 1.12, 11.8, 0.42, subtitle, size=16.5,
                                   color=MUTED, font=BODY_FONT))
    if number is not None:
        slide.elements.append(text(12.15, 7.04, 0.45, 0.25, f"{number:02d}", size=10,
                                   color="6B768C", bold=True, align="right"))
    slide.elements.append(text(0.75, 7.04, 6.4, 0.25,
                               "Transpilador Java → PHP  •  Compiladores e Paradigmas",
                               size=9.5, color="6B768C"))


# ---------------------------------------------------------------------------
# Slides
# ---------------------------------------------------------------------------


def build_deck() -> list[Slide]:
    slides: list[Slide] = []

    # 01 — Título -----------------------------------------------------------
    s = Slide(bg=WHITE, notes=(
        "Davi (0:00–0:30). Abertura: ‘Nas últimas apresentações vimos Java, "
        "tipos e controle de fluxo. Hoje a pergunta é: o mesmo programa roda "
        "fora da JVM?’ Apresente a equipe em uma frase."))
    s.elements += [
        Rect(0, 0, 6.667, 0.07, JAVA, None, radius=0.0),
        Rect(6.667, 0, 6.667, 0.07, PHP, None, radius=0.0),
        text(0.82, 0.42, 8.0, 0.3, "COMPILADORES E PARADIGMAS  •  2026", size=11,
             bold=True, color=JAVA_DARK, font=CODE_FONT),
        text(0.78, 0.92, 2.3, 0.9, "Java", size=56, bold=True,
             color=JAVA_DARK, font=HEAD_FONT),
        text(3.02, 0.96, 0.7, 0.85, "→", size=44, bold=True,
             color=MUTED, font=HEAD_FONT, align="center"),
        text(3.7, 0.92, 2.3, 0.9, "PHP", size=56, bold=True,
             color=PHP_DARK, font=HEAD_FONT),
        text(0.82, 2.05, 7.6, 0.5,
             "Um transpilador de Java 21 para PHP 8.1+",
             size=22, color=INK, font=BODY_FONT),
        text(0.82, 2.58, 7.4, 0.65,
             "34 programas executam nas duas linguagens; o diff compara a saída.",
             size=14.5, color=MUTED, font=BODY_FONT),
        Rect(0.82, 3.38, 1.15, 0.075, JAVA, None, radius=0.0),
        Rect(1.97, 3.38, 0.55, 0.075, PHP, None, radius=0.0),
        text(0.82, 3.66, 7.2, 0.4, "Davi Gledson  •  Bruno Eduardo", size=16,
             bold=True, color=INK),
        text(0.82, 4.06, 7.2, 0.4, "João Heitor  •  Gabriel Oliveira", size=16,
             bold=True, color=INK),
        text(0.82, 4.78, 7.2, 0.32,
             "34 EXEMPLOS  ·  155 TESTES  ·  34/34 NO DIFF",
             size=11.5, bold=True, color=JAVA_DARK, font=CODE_FONT),
        text(0.82, 5.2, 6.8, 0.35,
             "source level 21  →  PHP 8.1+", size=13, color=MUTED),
    ]
    s.elements.append(Rect(7.95, 1.15, 0.06, 4.55, JAVA, None, radius=0.0))
    s.elements.append(code(
        8.05, 1.15, 4.55, 4.55,
        [
            "// Hello.java",
            "public class Hello {",
            "  public static void main(",
            "      String[] args) {",
            "    System.out.println(",
            '        "Olá, mundo!");',
            "  }",
            "}",
            "",
            "// Hello.php",
            'JSystem::println("Olá, mundo!");',
            "",
            "// saída",
            "Olá, mundo!",
        ],
        title="HELLO.JAVA → HELLO.PHP",
        lang="java",
        size=12.2,
    ))
    s.elements.append(text(8.1, 5.86, 4.45, 0.35,
                           "código Java → código PHP legível", size=12,
                           color=MUTED, italic=True, align="center"))
    slides.append(s)

    # 02 — Recap ------------------------------------------------------------
    s = Slide(bg=WHITE, notes=(
        "Davi (0:30–1:15). Retome o que a turma já viu: Hello World, tipos e "
        "estruturas de controle. A frase-chave: ‘aquilo não era só teoria; "
        "são exatamente os programas que vamos executar em PHP agora’."))
    header(s, "O que já vimos", "As apresentações anteriores pararam no Java. Hoje ele vira PHP.", 2)
    cards = [
        ("01", "Hello World", "Classe, main e System.out.println. O primeiro contato com a sintaxe.", "public class Hello { ... }"),
        ("02", "Tipos e variáveis", "int, double, char, boolean, String, arrays e ArrayList.", "int x = 10;  String n = \"Ana\";"),
        ("03", "Controle de fluxo", "if/else, switch, for, while, break e continue.", "for (int i = 1; i <= 4; i++)"),
    ]
    for index, (num, title, body, snippet) in enumerate(cards):
        x = 0.75 + index * 3.95
        s.elements += [
            box(x, 1.72, 3.65, 3.45, fill=WHITE, line=BORDER, radius=0.02),
            Rect(x, 1.72, 3.65, 0.06, JAVA, None, radius=0.0),
            text(x + 0.28, 1.96, 0.8, 0.55, num, size=28, bold=True, color=JAVA_DARK),
            text(x + 0.28, 2.48, 3.05, 0.35, title, size=18.5, bold=True, color=INK),
            text(x + 0.28, 2.95, 3.05, 1.0, body, size=14.5, color=MUTED),
            box(x + 0.28, 4.17, 3.05, 0.62, fill=CODE_BG, radius=0.02),
            text(x + 0.4, 4.17, 2.82, 0.62, snippet, size=10.5, color=CODE_TEXT,
                 font=CODE_FONT, valign="middle"),
        ]
    s.elements += [
        box(0.75, 5.48, 5.55, 0.8, fill=JAVA_SOFT, line=None, radius=0.02),
        text(0.98, 5.62, 1.0, 0.4, "ANTES", size=10.5, bold=True,
             color=JAVA_DARK, font=CODE_FONT),
        text(1.9, 5.58, 4.2, 0.55, "só Java na JVM", size=17, bold=True, color=INK),
        Arrow(6.42, 5.62, 0.45, 0.42, "98A4B8"),
        box(6.98, 5.48, 5.55, 0.8, fill=PHP_SOFT, line=None, radius=0.02),
        text(7.2, 5.62, 1.1, 0.4, "AGORA", size=10.5, bold=True,
             color=PHP_DARK, font=CODE_FONT),
        text(8.25, 5.58, 4.1, 0.55, "Java e PHP, mesma saída", size=17,
             bold=True, color=PHP_DARK),
        text(0.8, 6.52, 11.7, 0.35,
             "A pergunta desta apresentação: o mesmo programa roda fora da JVM?",
             size=14.5, color=INK, italic=True),
    ]
    slides.append(s)

    # 03 — Desafio ----------------------------------------------------------
    s = Slide(bg=WHITE, notes=(
        "Davi (1:15–2:00). Explique que traduzir não é substituir palavras: "
        "tipagem, arrays, strings, exceções e biblioteca mudam. Mostre as tags e "
        "feche com o recorte: console e OOP dentro; Spring, threads e reflection fora."))
    header(s, "O desafio não é trocar palavras-chave",
           "Mesmos conceitos, mas tipo, execução e biblioteca mudam de uma linguagem para outra.", 3)
    java_items = [
        "Tipagem estática e nominal",
        "Execução na JVM",
        "Classes, interfaces e coleta de lixo",
        "Biblioteca padrão rica",
    ]
    php_items = [
        "Tipagem dinâmica / gradual",
        "Execução por requisição",
        "Arrays associativos",
        "Sem sobrecarga de métodos",
    ]
    for x, title, color, fill, tip, items in [
        (0.75, "Java", JAVA_DARK, JAVA, "O tipo é checado antes de executar.", java_items),
        (7.45, "PHP", PHP_DARK, PHP, "O tipo é checado durante a execução.", php_items),
    ]:
        s.elements += [
            box(x, 1.65, 5.1, 3.55, fill=WHITE, line=BORDER, radius=0.02),
            Rect(x, 1.65, 5.1, 0.06, fill, None, radius=0.0),
            text(x + 0.3, 1.88, 4.5, 0.4, title, size=22, bold=True, color=color,
                 font=HEAD_FONT),
        ]
        for i, item in enumerate(items):
            s.elements.append(text(x + 0.32, 2.48 + i * 0.52, 4.45, 0.35,
                                   f"•  {item}", size=15, color=INK))
        s.elements += [
            Rect(x + 0.32, 4.55, 4.45, 0.012, BORDER, None, radius=0.0),
            text(x + 0.32, 4.68, 4.45, 0.3, tip, size=13, color=MUTED, italic=True),
        ]
    s.elements += [
        Arrow(6.02, 3.12, 1.25, 0.55, "98A4B8"),
        text(5.7, 2.65, 1.9, 0.35, "transpilar", size=11.5, bold=True,
             color=MUTED, align="center"),
        *chip(1.0, 5.55, 3.55, 0.42, "JAVA 21", fill=JAVA_SOFT, color=JAVA_DARK),
        *chip(4.9, 5.55, 3.1, 0.42, "PHP 8.1+", fill=PHP_SOFT, color=PHP_DARK),
        *chip(8.35, 5.55, 4.05, 0.42, "DIFF JAVA×PHP", fill=GREEN_SOFT, color=GREEN),
        text(0.8, 6.35, 11.7, 0.5,
             "Recorte: Java de console e OOP. Fora: Spring, threads e reflection completa.",
             size=15.5, color=MUTED, align="center"),
    ]
    slides.append(s)

    # 04 — Pipeline ---------------------------------------------------------
    s = Slide(bg=WHITE, notes=(
        "Bruno (2:00–2:50). Mostre as cinco etapas como uma linha de montagem. "
        "Destaque que a AST tipada é a IR e que o runtime PHP é parte do "
        "produto, não um detalhe."))
    header(s, "Como funciona: as cinco etapas da tradução",
           "Do arquivo .java ao .php gerado, sem pular nenhuma fase.", 4)
    stages = [
        ("Java", ".java", "código de entrada", INK, WHITE, JAVA),
        ("Lexer", "tokens", "quebra em tokens", WHITE, INK, None),
        ("Parser", "AST", "monta a árvore", WHITE, INK, None),
        ("Semântica", "AST tipada", "resolve tipos e escopos", WHITE, INK, None),
        ("Codegen", ".php", "escreve PHP", WHITE, INK, None),
        ("Runtime", "execução", "biblioteca em PHP", PHP_SOFT, PHP_DARK, PHP),
    ]
    x0, gap, w, h = 0.78, 0.24, 1.78, 1.38
    for i, (name, mid, caption, fill, color, accent) in enumerate(stages):
        x = x0 + i * (w + gap)
        s.elements += [
            box(x, 2.15, w, h, fill=fill, line=BORDER if fill != INK else None, radius=0.02),
            text(x + 0.12, 2.32, w - 0.24, 0.3, name, size=16, bold=True,
                 color=color, align="center"),
            text(x + 0.1, 2.72, w - 0.2, 0.3, mid, size=11, bold=True,
                 color=WHITE if fill == INK else INK, align="center",
                 font=CODE_FONT),
            text(x + 0.08, 3.07, w - 0.16, 0.34, caption, size=10.5,
                 color="C9D6F5" if fill == INK else MUTED, align="center"),
        ]
        if accent:
            s.elements.append(Rect(x, 3.48, w, 0.05, accent, None, radius=0.0))
        if i < len(stages) - 1:
            s.elements.append(Arrow(x + w + 0.015, 2.7, 0.21, 0.26, "98A4B8"))
    s.elements += [
        box(0.78, 4.22, 11.78, 1.0, fill=NEUTRAL_SOFT, line=BORDER, radius=0.02),
        Rect(0.78, 4.22, 0.06, 1.0, JAVA, None, radius=0.0),
        Rect(12.5, 4.22, 0.06, 1.0, PHP, None, radius=0.0),
        text(1.05, 4.4, 8.6, 0.3, "AST TIPADA = REPRESENTAÇÃO INTERMEDIÁRIA", size=10.5, bold=True,
             color=JAVA_DARK, font=CODE_FONT),
        text(1.05, 4.68, 11.2, 0.38,
             "É a estrutura entre o parser e o codegen; cada nó carrega linha, coluna e tipo.",
             size=14.5, color=INK),
        *chip(0.8, 5.65, 2.45, 0.42, "PLY / LALR(1)", fill=JAVA_SOFT, color=JAVA_DARK),
        *chip(3.4, 5.65, 2.4, 0.42, "SOURCE 21", fill=JAVA_SOFT, color=JAVA_DARK),
        *chip(5.95, 5.65, 2.15, 0.42, "PHP 8.1+", fill=PHP_SOFT, color=PHP_DARK),
        text(0.8, 6.35, 11.7, 0.4,
             "O parser monta a estrutura; a semântica decide os tipos; o codegen só escreve PHP.",
             size=14.5, color=MUTED, align="center"),
    ]
    slides.append(s)

    # 05 — Decisões ---------------------------------------------------------
    s = Slide(bg=WHITE, notes=(
        "Bruno (2:50–3:40). Não explique a gramática inteira. Fale de três "
        "decisões: TYPEID para desambiguar declaração/indexação, AST tipada "
        "como IR e runtime shims. Termine mostrando a tabela de tradução."))
    header(s, "Três decisões que fizeram o projeto caber no semestre",
           "O que cada fase resolve — e por que ela não pode ser pulada.", 5)
    decisions = [
        ("FRENTE", "Léxico + sintático", [
            "PLY/LALR(1), com linha e coluna",
            "TYPEID: Conta c ≠ contas[i]",
            "AST em dataclasses inspecionável",
        ], JAVA, JAVA_DARK, "Evita ambiguidade entre tipo e índice."),
        ("SEMÂNTICA", "Tipos e símbolos", [
            "tabela de símbolos por escopo",
            "compatibilidade e herança",
            "erro com arquivo:linha:coluna",
        ], INK, INK, "Checa tipos antes de gerar código."),
        ("SAÍDA", "PHP legível", [
            "emissor com precedência",
            "runtime: JString, JArrayList",
            "namespace/use + autoloader",
        ], PHP, PHP_DARK, "O PHP gerado não depende da JVM."),
    ]
    for index, (kicker, title, items, accent, color, tip) in enumerate(decisions):
        x = 0.75 + index * 3.95
        s.elements += [
            box(x, 1.7, 3.65, 3.25, fill=WHITE, line=BORDER, radius=0.02),
            Rect(x, 1.7, 3.65, 0.06, accent, None, radius=0.0),
            text(x + 0.26, 1.92, 3.05, 0.3, kicker, size=10.5, bold=True,
                 color=color, font=CODE_FONT),
            text(x + 0.26, 2.2, 3.05, 0.35, title, size=17, bold=True, color=INK),
        ]
        for i, item in enumerate(items):
            s.elements.append(text(x + 0.26, 2.75 + i * 0.52, 3.1, 0.5,
                                   f"•  {item}", size=13.5, color=MUTED))
        s.elements += [
            Rect(x + 0.26, 4.26, 3.1, 0.012, BORDER, None, radius=0.0),
            text(x + 0.26, 4.38, 3.1, 0.4, tip, size=12.5, color=MUTED, italic=True),
        ]
    s.elements += [
        box(0.75, 5.35, 11.8, 1.0, fill=CODE_BG, radius=0.02),
        text(1.0, 5.46, 11.3, 0.26,
             "System.out.println → JSystem::println      for-each → foreach",
             size=11.5, color=CODE_TEXT, font=CODE_FONT),
        text(1.0, 5.76, 11.3, 0.26,
             "int / int → intdiv                          String + → JString::concat",
             size=11.5, color=CODE_TEXT, font=CODE_FONT),
        text(1.0, 6.06, 11.3, 0.26,
             "new ArrayList<>() → new JArrayList()        List.of(...) → JArrayList::of(...)",
             size=11.5, color=CODE_COMMENT, font=CODE_FONT),
        text(0.8, 6.55, 11.7, 0.4,
             "Sem TYPEID, Conta c e contas[i] são ambíguos. Sem AST tipada, o erro de tipo não tem linha/coluna.",
             size=14, color=MUTED, align="center"),
    ]
    slides.append(s)

    # 06 — Demo 1 -----------------------------------------------------------
    s = Slide(bg=WHITE, notes=(
        "Bruno (3:40–4:50). Demo: ‘java examples/Escolhas.java’ e depois "
        "‘make demo FILE=examples/Escolhas.java’. Mostre que a saída é "
        "idêntica e que o diff confirma. Se falhar, use o plano B."))
    header(s, "Demo 1 — Controle de fluxo",
           "O switch vira switch (true) com comparação ===; a saída é comparada linha a linha.", 6)
    s.elements.append(code(
        0.75, 1.5, 6.15, 5.0,
        [
            "for (int i = 1; i <= 4; i++) {",
            "  switch (i) {",
            "    case 1:",
            '      System.out.println("um");',
            "      break;",
            "    case 2:",
            "    case 3:",
            '      System.out.println("dois ou tres");',
            "      break;",
            "    default:",
            '      System.out.println("outro");',
            "  }",
            "}",
            "",
            'String s = "b";',
            "switch (s) {",
            '  case "b":',
            '    System.out.println("B");',
            "    break;",
            "  default:",
            '    System.out.println("?");',
            "}",
        ],
        title="Escolhas.java",
        lang="java",
        size=10.5,
    ))
    s.elements.append(code(
        7.15, 1.5, 5.4, 5.0,
        [
            "um",
            "dois ou tres",
            "dois ou tres",
            "outro",
            "B",
            "",
            "java  examples/Escolhas.java",
            "make demo FILE=examples/Escolhas.java",
            "",
            "[Escolhas]",
            "  OK",
        ],
        title="SAÍDA — JAVA = PHP",
        lang="text",
        size=12.0,
    ))
    s.elements.append(text(0.8, 6.62, 11.7, 0.3,
                           "JAVA = PHP   ·   34/34 NO DIFF   ·   155 TESTES",
                           size=11.5, bold=True, color=JAVA_DARK, font=CODE_FONT))
    slides.append(s)

    # 07 — Demo 2 -----------------------------------------------------------
    s = Slide(bg=WHITE, notes=(
        "João Heitor (4:50–6:10). Demo com classes, herança, ArrayList e "
        "for-each. Mostre que ‘extends/super’ e as coleções sobrevivem à "
        "tradução. Se o tempo apertar, pule a execução e mostre a saída."))
    header(s, "Demo 2 — OOP e coleções",
           "ContaCorrente entra como Conta; o for-each chama os métodos sobrescritos.", 7)
    s.elements.append(code(
        0.75, 1.55, 6.45, 4.55,
        [
            "List<Conta> contas = new ArrayList<>();",
            'contas.add(new Conta("Ana", 100.0));',
            'contas.add(new Conta("Bia", 250.0));',
            'contas.add(new ContaCorrente("Caio",',
            "    300.0, 100.0));",
            "",
            "double total = 0.0;",
            "for (Conta c : contas) {",
            "  c.depositar(10.0);",
            "  total += c.getSaldo();",
            "  System.out.println(",
            '      c.getTitular() + ": " + c.getSaldo());',
            "}",
            'System.out.println("Total: " + total',
            '    + " / contas=" + contas.size());',
        ],
        title="BancoLista.java",
        lang="java",
        size=10.6,
    ))
    s.elements.append(code(
        7.45, 1.55, 5.1, 4.55,
        [
            "Ana: 110.0",
            "Bia: 260.0",
            "Caio: 310.0",
            "Total: 680.0 / contas=3",
            "",
            "[BancoLista]",
            "  OK",
            "",
            "extends + super",
            "ArrayList + for-each",
        ],
        title="SAÍDA — JAVA = PHP",
        lang="text",
        size=12.0,
    ))
    s.elements.append(text(0.8, 6.3, 11.7, 0.3,
                           "JAVA = PHP   ·   3 CONTAS   ·   1 LOOP POLIMÓRFICO",
                           size=11.5, bold=True, color=JAVA_DARK, font=CODE_FONT))
    slides.append(s)

    # 08 — Demo 3 -----------------------------------------------------------
    s = Slide(bg=WHITE, notes=(
        "João Heitor (6:10–7:30). Mostre que o projeto foi além do Java "
        "básico: o switch com pattern matching, guards e case null. A saída "
        "prova a execução. Cite também records, sealed, List.of e Optional."))
    header(s, "Demo 3 — Switch por tipo no Java 21",
           "O switch olha o tipo do objeto; when adiciona uma condição e case null tem um caso próprio.", 8)
    s.elements.append(code(
        0.75, 1.5, 6.55, 5.0,
        [
            "static void descrever(Forma forma) {",
            "  switch (forma) {",
            "    case Circulo c when c.raio() > 1 ->",
            '        System.out.println("circulo grande");',
            "    case Circulo c ->",
            "        System.out.println(",
            '            "circulo " + c.raio());',
            "    case Quadrado q ->",
            "        System.out.println(",
            '            "quadrado " + q.lado());',
            "    case null ->",
            '        System.out.println("nulo");',
            "    default ->",
            '        System.out.println("outro");',
            "  }",
            "",
            "  String nome = switch (forma) {",
            '    case Circulo c -> "C";',
            '    case Quadrado q -> "Q";',
            '    case null -> "N";',
            '    default -> "?";',
            "  };",
            "  System.out.println(nome);",
            "}",
        ],
        title="SwitchPatterns.java",
        lang="java",
        size=9.7,
    ))
    s.elements.append(code(
        7.55, 1.5, 5.0, 5.0,
        [
            "circulo grande",
            "C",
            "quadrado 3.0",
            "Q",
            "nulo",
            "N",
            "circulo 0.5",
            "C",
            "",
            "[SwitchPatterns]",
            "  OK",
        ],
        title="SAÍDA — JAVA = PHP",
        lang="text",
        size=12.0,
    ))
    s.elements.append(text(0.8, 6.62, 11.7, 0.3,
                           "JAVA = PHP   ·   PATTERN SWITCH   ·   CASE NULL   ·   GUARDS",
                           size=11.5, bold=True, color=JAVA_DARK, font=CODE_FONT))
    slides.append(s)

    # 09 — Projeto e resultados --------------------------------------------
    s = Slide(bg=WHITE, notes=(
        "Gabriel (7:30–8:50). Mostre que não é só arquivo solto: o modo "
        "projeto lida com pacotes, namespace, autoloader e run.php. Feche "
        "com os números: 34 exemplos, 155 testes, 34/34 e projeto OK."))
    header(s, "Modo projeto: 4 classes em 3 pacotes",
           "package vira namespace; o bootstrap registra o autoloader e o run.php chama app\\Main.", 9)
    s.elements += [
        box(0.75, 1.65, 5.55, 4.25, fill=CODE_BG, radius=0.02),
        text(1.0, 1.82, 5.0, 0.3, "tests/project/src/", size=11.5, bold=True,
             color="AFC0E8", font=CODE_FONT),
        text(1.0, 2.2, 5.05, 2.8,
             "Main.java                 package app\n"
             "model/\n"
             "  Conta.java              package model\n"
             "  ContaCorrente.java\n"
             "error/\n"
             "  SaldoInsuficienteException.java\n"
             "\n"
             "$ php build/project/php/run.php\n"
             "Ana: 100.0\n"
             "Bia: 200.0 (limite 50.0)\n"
             "erro: saldo insuficiente para Ana",
             size=10.5, color=CODE_TEXT, font=CODE_FONT, spacing=1.15),
        text(1.0, 5.28, 5.0, 0.35,
             "package → namespace   import → use",
             size=11, color=CODE_COMMENT, font=CODE_FONT),
        box(6.65, 1.65, 5.9, 0.9, fill=NEUTRAL_SOFT, line=BORDER, radius=0.02),
        Rect(6.65, 1.65, 0.06, 0.9, PHP, None, radius=0.0),
        text(6.9, 1.8, 5.4, 0.55,
             "transpilar src/ -o build/project --main Main\nphp build/project/php/run.php",
             size=11.5, color=INK, font=CODE_FONT),
    ]
    kpis = [
        ("34", "exemplos Java"),
        ("155", "testes unitários"),
        ("34/34", "casos no diff"),
        ("OK", "projeto + CI"),
    ]
    for index, (value, label) in enumerate(kpis):
        x = 6.65 + (index % 2) * 3.0
        y = 2.85 + (index // 2) * 1.05
        s.elements += [
            box(x, y, 2.75, 0.86, fill=WHITE, line=BORDER, radius=0.02),
            Rect(x, y, 2.75, 0.05, [JAVA, PHP, JAVA, GREEN][index], None, radius=0.0),
            text(x + 0.18, y + 0.1, 1.1, 0.5, value, size=22, bold=True,
                 color=[JAVA_DARK, PHP_DARK, JAVA_DARK, GREEN][index]),
            text(x + 1.25, y + 0.24, 1.4, 0.35, label, size=10.5, color=MUTED),
        ]
    s.elements += [
        box(6.65, 5.1, 5.9, 0.8, fill=GREEN_SOFT, line=None, radius=0.02),
        text(6.9, 5.25, 5.45, 0.35,
             "make check  →  155 passed  •  34/34  •  [projeto] OK",
             size=11.5, bold=True, color=GREEN, font=CODE_FONT),
        text(0.8, 6.35, 11.7, 0.35,
             "34 programas de exemplo, um teste diferencial para cada um.",
             size=14, color=MUTED, align="center"),
    ]
    slides.append(s)

    # 10 — Limites e fechamento --------------------------------------------
    s = Slide(bg=WHITE, notes=(
        "Gabriel (8:50–10:00). Seja honesto sobre o recorte e mostre os "
        "próximos passos. Feche com a frase final e abra para perguntas."))
    header(s, "Limites conscientes, próximos passos",
           "O recorte para no console e na OOP; a lista abaixo mostra o que fica para depois.", 10)
    limits = [
        "Sem Spring/JPA/Lombok",
        "Sem reflection completa",
        "Sem threads/concorrência",
        "Sem sobrecarga de usuário",
        "Sem Java 21 completo (record patterns, exaustividade)",
    ]
    future = [
        "Mais biblioteca Java 21",
        "Record patterns e switch exaustivo",
        "Tipos boxed e genéricos de usuário",
        "Source maps e diagnósticos melhores",
        "Build incremental / cache",
    ]
    for x, title, accent, color, items in [
        (0.75, "O que fica de fora", RED, RED, limits),
        (6.75, "Próximos passos", PHP, PHP_DARK, future),
    ]:
        s.elements += [
            box(x, 1.65, 5.75, 3.55, fill=WHITE, line=BORDER, radius=0.02),
            Rect(x, 1.65, 5.75, 0.06, accent, None, radius=0.0),
            text(x + 0.3, 1.9, 5.1, 0.35, title, size=18, bold=True, color=color,
                 font=HEAD_FONT),
        ]
        for i, item in enumerate(items):
            s.elements.append(text(x + 0.3, 2.45 + i * 0.5, 5.15, 0.35,
                                   f"•  {item}", size=14, color=INK))
    s.elements += [
        box(0.75, 5.48, 11.8, 0.75, fill=NEUTRAL_SOFT, line=BORDER, radius=0.02),
        text(1.0, 5.62, 11.3, 0.4,
             "34 exemplos, 155 testes e um projeto multi-arquivo passam em make check.",
             size=15.5, color=INK, align="center"),
        text(0.75, 6.35, 6.5, 0.55, "Obrigado!", size=30, bold=True, color=PHP_DARK,
             font=HEAD_FONT),
        text(7.3, 6.38, 5.2, 0.35,
             "Davi  •  Bruno  •  João Heitor  •  Gabriel",
             size=12.5, color=MUTED, align="right"),
        text(7.3, 6.7, 5.2, 0.22,
             "github.com/davigledson/transpilador-java-para-php",
             size=9, color="6B768C", font=CODE_FONT, align="right"),
    ]
    slides.append(s)

    return slides


# ---------------------------------------------------------------------------
# Renderização PPTX
# ---------------------------------------------------------------------------


def set_text_frame(tf, value: str, *, size, color, bold, italic, font, align,
                   valign, spacing, margin):
    tf.word_wrap = True
    tf.margin_left = Inches(margin)
    tf.margin_right = Inches(margin)
    tf.margin_top = Inches(margin)
    tf.margin_bottom = Inches(margin)
    tf.vertical_anchor = {
        "top": MSO_ANCHOR.TOP,
        "middle": MSO_ANCHOR.MIDDLE,
        "bottom": MSO_ANCHOR.BOTTOM,
    }[valign]
    tf.clear()
    paragraphs = value.split("\n")
    for index, line in enumerate(paragraphs):
        p = tf.paragraphs[0] if index == 0 else tf.add_paragraph()
        p.alignment = {
            "left": PP_ALIGN.LEFT,
            "center": PP_ALIGN.CENTER,
            "right": PP_ALIGN.RIGHT,
        }[align]
        p.space_before = Pt(0)
        p.space_after = Pt(0)
        p.line_spacing = spacing
        run = p.add_run()
        run.text = line if line else " "
        run.font.name = font
        run.font.size = Pt(size)
        run.font.bold = bold
        run.font.italic = italic
        run.font.color.rgb = hex_rgb(color)


def highlight_segments(line: str, lang: str) -> list[tuple[str, str]]:
    if lang == "text":
        if line.startswith("[") and "OK" in line:
            return [(line, GREEN)]
        if line.startswith("java ") or line.startswith("make "):
            return [(line, JAVA_DARK)]
        return [(line or " ", CODE_TEXT)]

    if "//" in line:
        code_part, comment = line.split("//", 1)
        comment = "//" + comment
    else:
        code_part, comment = line, ""

    keywords = JAVA_KEYS if lang == "java" else PHP_KEYS
    tokens = re.findall(
        r'"(?:\\.|[^"\\])*"|\'(?:\\.|[^\'\\])*\'|[A-Za-z_$][A-Za-z0-9_$]*'
        r'|\d+(?:\.\d+)?|\s+|.',
        code_part,
    )
    segments: list[tuple[str, str]] = []
    for token in tokens:
        if token.startswith(('"', "'")):
            color = CODE_STR
        elif token in keywords:
            color = CODE_KEY
        elif token[0].isdigit():
            color = CODE_NUM
        else:
            color = CODE_TEXT
        segments.append((token, color))
    if comment:
        segments.append((comment, CODE_COMMENT))
    return segments or [(" ", CODE_TEXT)]


def add_code_pptx(slide, element: Code):
    shape = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE,
        Inches(element.x), Inches(element.y), Inches(element.w), Inches(element.h),
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = hex_rgb(CODE_BG)
    shape.line.color.rgb = hex_rgb(CODE_TOP)
    shape.line.width = Pt(1)

    top = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE,
        Inches(element.x), Inches(element.y), Inches(element.w), Inches(0.42),
    )
    top.fill.solid()
    top.fill.fore_color.rgb = hex_rgb(CODE_TOP)
    top.line.fill.background()

    tag_color = JAVA_DARK if element.lang == "java" else PHP_DARK
    tag_label = "JAVA" if element.lang == "java" else "PHP"
    tag = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE,
        Inches(element.x + 0.18), Inches(element.y + 0.1),
        Inches(0.62), Inches(0.22),
    )
    tag.fill.solid()
    tag.fill.fore_color.rgb = hex_rgb(tag_color)
    tag.line.fill.background()
    set_text_frame(tag.text_frame, tag_label, size=8, color=WHITE,
                   bold=True, italic=False, font=CODE_FONT, align="center",
                   valign="middle", spacing=1.0, margin=0)

    if element.title:
        tb = slide.shapes.add_textbox(
            Inches(element.x + 0.92), Inches(element.y + 0.08),
            Inches(element.w - 1.05), Inches(0.26),
        )
        set_text_frame(tb.text_frame, element.title, size=8.5, color=element.title_color,
                       bold=True, italic=False, font=BODY_FONT, align="left",
                       valign="middle", spacing=1.0, margin=0)

    body = slide.shapes.add_textbox(
        Inches(element.x + 0.28), Inches(element.y + 0.58),
        Inches(element.w - 0.5), Inches(element.h - 0.72),
    )
    tf = body.text_frame
    tf.word_wrap = True
    tf.margin_left = 0
    tf.margin_right = 0
    tf.margin_top = 0
    tf.margin_bottom = 0
    tf.vertical_anchor = MSO_ANCHOR.TOP
    tf.clear()
    for index, line in enumerate(element.lines):
        p = tf.paragraphs[0] if index == 0 else tf.add_paragraph()
        p.space_before = Pt(0)
        p.space_after = Pt(0)
        p.line_spacing = 1.05
        for segment, color in highlight_segments(line, element.lang):
            run = p.add_run()
            run.text = segment
            run.font.name = CODE_FONT
            run.font.size = Pt(element.size)
            run.font.color.rgb = hex_rgb(color)


def build_pptx(slides: list[Slide], path: Path):
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    prs.core_properties.title = "Transpilador Java → PHP"
    prs.core_properties.author = "Davi Gledson, Bruno Eduardo, João Heitor, Gabriel Oliveira"
    prs.core_properties.subject = "Compiladores e Paradigmas de Programação — 2026"
    prs.core_properties.keywords = "Java, PHP, transpilador, compiladores, PLY"
    blank = prs.slide_layouts[6]

    for slide_spec in slides:
        slide = prs.slides.add_slide(blank)
        slide.background.fill.solid()
        slide.background.fill.fore_color.rgb = hex_rgb(slide_spec.bg)

        for element in slide_spec.elements:
            if isinstance(element, Rect):
                shape = slide.shapes.add_shape(
                    MSO_SHAPE.ROUNDED_RECTANGLE if element.radius else MSO_SHAPE.RECTANGLE,
                    Inches(element.x), Inches(element.y),
                    Inches(element.w), Inches(element.h),
                )
                if element.radius:
                    shape.adjustments[0] = element.radius
                if element.fill:
                    shape.fill.solid()
                    shape.fill.fore_color.rgb = hex_rgb(element.fill)
                else:
                    shape.fill.background()
                if element.line:
                    shape.line.color.rgb = hex_rgb(element.line)
                    shape.line.width = Pt(element.lw)
                else:
                    shape.line.fill.background()
            elif isinstance(element, Text):
                tb = slide.shapes.add_textbox(
                    Inches(element.x), Inches(element.y),
                    Inches(element.w), Inches(element.h),
                )
                set_text_frame(
                    tb.text_frame, element.text, size=element.size,
                    color=element.color, bold=element.bold, italic=element.italic,
                    font=element.font, align=element.align, valign=element.valign,
                    spacing=element.spacing, margin=element.margin,
                )
            elif isinstance(element, Code):
                add_code_pptx(slide, element)
            elif isinstance(element, Arrow):
                shape = slide.shapes.add_shape(
                    MSO_SHAPE.RIGHT_ARROW,
                    Inches(element.x), Inches(element.y),
                    Inches(element.w), Inches(element.h),
                )
                shape.fill.solid()
                shape.fill.fore_color.rgb = hex_rgb(element.color)
                shape.line.fill.background()
            elif isinstance(element, Line):
                connector = slide.shapes.add_connector(
                    MSO_CONNECTOR.STRAIGHT,
                    Inches(element.x1), Inches(element.y1),
                    Inches(element.x2), Inches(element.y2),
                )
                connector.line.color.rgb = hex_rgb(element.color)
                connector.line.width = Pt(element.lw)

        if slide_spec.notes:
            slide.notes_slide.notes_text_frame.text = slide_spec.notes

    prs.save(path)


# ---------------------------------------------------------------------------
# Renderização PNG (prévia)
# ---------------------------------------------------------------------------

SCALE = 144


def px(value: float) -> int:
    return int(round(value * SCALE))


def pc(value: str) -> str:
    """Converte 'RRGGBB' para o formato aceito pelo Pillow."""
    return "#" + value.lstrip("#")


def load_font(font_name: str, size_pt: float, bold: bool = False, italic: bool = False):
    if font_name in (CODE_FONT, "mono"):
        path = "/usr/share/fonts/TTF/DejaVuSansMono.ttf"
        if bold:
            path = "/usr/share/fonts/TTF/DejaVuSansMono-Bold.ttf"
    elif font_name == HEAD_FONT:
        path = "/usr/share/fonts/liberation/LiberationSans-Bold.ttf" if bold else "/usr/share/fonts/liberation/LiberationSans-Regular.ttf"
    else:
        if bold and italic:
            path = "/usr/share/fonts/liberation/LiberationSans-BoldItalic.ttf"
        elif bold:
            path = "/usr/share/fonts/liberation/LiberationSans-Bold.ttf"
        elif italic:
            path = "/usr/share/fonts/liberation/LiberationSans-Italic.ttf"
        else:
            path = "/usr/share/fonts/liberation/LiberationSans-Regular.ttf"
    return ImageFont.truetype(path, int(round(size_pt * 2)))


def wrap_text(value: str, font, max_width: int) -> list[str]:
    lines: list[str] = []
    for paragraph in value.split("\n"):
        if not paragraph:
            lines.append("")
            continue
        words = paragraph.split(" ")
        current = ""
        for word in words:
            candidate = word if not current else current + " " + word
            if font.getlength(candidate) <= max_width or not current:
                current = candidate
            else:
                lines.append(current)
                current = word
        lines.append(current)
    return lines


def draw_text(draw, element: Text):
    font = load_font(element.font, element.size, element.bold, element.italic)
    width = px(element.w)
    height = px(element.h)
    lines = wrap_text(element.text, font, width)
    line_height = int(font.size * 1.25)
    total = line_height * len(lines)
    if element.valign == "middle":
        y = px(element.y) + (height - total) // 2
    elif element.valign == "bottom":
        y = px(element.y) + height - total
    else:
        y = px(element.y)
    for line in lines:
        if element.align == "center":
            x = px(element.x) + (width - font.getlength(line)) / 2
        elif element.align == "right":
            x = px(element.x) + width - font.getlength(line)
        else:
            x = px(element.x)
        draw.text((x, y), line, font=font, fill=pc(element.color))
        y += line_height


def draw_code(draw, element: Code):
    draw.rectangle(
        [px(element.x), px(element.y), px(element.x + element.w), px(element.y + element.h)],
        fill=pc(CODE_BG),
    )
    draw.rectangle(
        [px(element.x), px(element.y), px(element.x + element.w), px(element.y + 0.42)],
        fill=pc(CODE_TOP),
    )
    tag_color = JAVA_DARK if element.lang == "java" else PHP_DARK
    tag_label = "JAVA" if element.lang == "java" else "PHP"
    tag_box = [px(element.x + 0.18), px(element.y + 0.1),
               px(element.x + 0.8), px(element.y + 0.32)]
    draw.rectangle(tag_box, fill=pc(tag_color))
    tag_font = load_font(CODE_FONT, 8, True)
    tw = tag_font.getlength(tag_label)
    draw.text((tag_box[0] + (tag_box[2] - tag_box[0] - tw) / 2,
               tag_box[1] + (tag_box[3] - tag_box[1] - tag_font.size) / 2 - 2),
              tag_label, font=tag_font, fill=pc(WHITE))
    if element.title:
        font = load_font(BODY_FONT, 8.5, True)
        draw.text((px(element.x + 0.92), px(element.y + 0.1)), element.title,
                  font=font, fill=pc(element.title_color))
    font = load_font(CODE_FONT, element.size)
    line_height = int(font.size * 1.32)
    y = px(element.y + 0.6)
    for line in element.lines:
        x = px(element.x + 0.28)
        for segment, color in highlight_segments(line, element.lang):
            draw.text((x, y), segment, font=font, fill=pc(color))
            x += font.getlength(segment)
        y += line_height


def build_previews(slides: list[Slide], out_dir: Path):
    out_dir.mkdir(exist_ok=True)
    for index, slide_spec in enumerate(slides, start=1):
        image = Image.new("RGB", (px(13.333), px(7.5)), pc(slide_spec.bg))
        draw = ImageDraw.Draw(image)
        for element in slide_spec.elements:
            if isinstance(element, Rect):
                rect = [px(element.x), px(element.y),
                        px(element.x + element.w), px(element.y + element.h)]
                if element.radius:
                    draw.rounded_rectangle(rect, radius=px(element.radius),
                                           fill=pc(element.fill) if element.fill else None,
                                           outline=pc(element.line) if element.line else None,
                                           width=max(1, int(element.lw * 2)) if element.line else 1)
                else:
                    draw.rectangle(rect, fill=pc(element.fill) if element.fill else None,
                                   outline=pc(element.line) if element.line else None,
                                   width=max(1, int(element.lw * 2)) if element.line else 1)
            elif isinstance(element, Text):
                draw_text(draw, element)
            elif isinstance(element, Code):
                draw_code(draw, element)
            elif isinstance(element, Arrow):
                x, y, w, h = px(element.x), px(element.y), px(element.w), px(element.h)
                shaft = h * 0.32
                head = h * 0.58
                points = [
                    (x, y + (h - shaft) / 2), (x + w - head, y + (h - shaft) / 2),
                    (x + w - head, y), (x + w, y + h / 2),
                    (x + w - head, y + h), (x + w - head, y + (h + shaft) / 2),
                    (x, y + (h + shaft) / 2),
                ]
                draw.polygon(points, fill=pc(element.color))
            elif isinstance(element, Line):
                draw.line([px(element.x1), px(element.y1), px(element.x2), px(element.y2)],
                          fill=pc(element.color), width=max(1, int(element.lw * 2)))
        image.save(out_dir / f"slide-{index:02d}.png")

    pages = [
        Image.open(out_dir / f"slide-{index:02d}.png").convert("RGB")
        for index in range(1, len(slides) + 1)
    ]
    pages[0].save(
        out_dir / "deck-preview.pdf",
        save_all=True,
        append_images=pages[1:],
        resolution=float(SCALE),
    )


def main() -> None:
    slides = build_deck()
    build_pptx(slides, OUT_PPTX)
    build_previews(slides, OUT_PREVIEW)
    print(f"PPTX: {OUT_PPTX}")
    print(f"Prévias: {OUT_PREVIEW}/slide-01.png ... slide-{len(slides):02d}.png")


if __name__ == "__main__":
    main()
