#!/usr/bin/env python3
"""Analisador descendente recursivo para a gramática da questão extra.

Gramática após remover recursão à esquerda e fatorar:

    S  -> a [ A ] S'
    S' -> [ A ] S' | λ
    A  -> a [ A ] S' | B
    B  -> C : C | C
    C  -> c | λ

A gramática NÃO é LL(1): existe conflito em M[B, c], porque B pode ser
C : C ou apenas C. Por isso o método parse_B tenta C : C e, se não houver
':', volta e tenta C. O restante segue a tabela LL(1).

Uso:
    python3 analisador_ll.py
"""

from __future__ import annotations


class ErroSintatico(Exception):
    """Erro com a posição (0-based) e o token encontrado."""

    def __init__(self, pos: int, esperado: str, encontrado: str) -> None:
        self.pos = pos
        self.esperado = esperado
        self.encontrado = encontrado
        super().__init__(
            f"posição {pos + 1}: esperava {esperado!r}, encontrou {encontrado!r}"
        )


class Parser:
    def __init__(self, entrada: str) -> None:
        self.entrada = entrada
        self.tokens = list(entrada) + ["$"]
        self.pos = 0
        self.trace: list[str] = []

    def atual(self) -> str:
        return self.tokens[self.pos]

    def consumir(self, esperado: str) -> None:
        if self.atual() != esperado:
            raise ErroSintatico(self.pos, esperado, self.atual())
        self.trace.append(f"consome {esperado!r}")
        self.pos += 1

    def produzir(self, regra: str) -> None:
        self.trace.append(regra)

    def parse(self) -> list[str]:
        self.parse_S()
        if self.atual() != "$":
            raise ErroSintatico(self.pos, "$", self.atual())
        return self.trace

    # S -> a [ A ] S'
    def parse_S(self) -> None:
        self.produzir("S -> a [ A ] S'")
        self.consumir("a")
        self.consumir("[")
        self.parse_A()
        self.consumir("]")
        self.parse_S_linha()

    # S' -> [ A ] S' | λ
    def parse_S_linha(self) -> None:
        if self.atual() == "[":
            self.produzir("S' -> [ A ] S'")
            self.consumir("[")
            self.parse_A()
            self.consumir("]")
            self.parse_S_linha()
        else:
            self.produzir("S' -> λ")

    # A -> a [ A ] S' | B
    # O 'a' decide a produção; os demais tokens vão para B.
    def parse_A(self) -> None:
        if self.atual() == "a":
            self.produzir("A -> a [ A ] S'")
            self.consumir("a")
            self.consumir("[")
            self.parse_A()
            self.consumir("]")
            self.parse_S_linha()
        else:
            self.produzir("A -> B")
            self.parse_B()

    # B -> C : C | C
    # Conflito LL(1) em M[B, c]: tenta C : C e faz backtracking para C.
    def parse_B(self) -> None:
        inicio = self.pos
        inicio_trace = len(self.trace)
        try:
            self.produzir("B -> C : C")
            self.parse_C()
            self.consumir(":")
            self.parse_C()
        except ErroSintatico:
            self.pos = inicio
            del self.trace[inicio_trace:]
            self.produzir("B -> C")
            self.parse_C()

    # C -> c | λ
    def parse_C(self) -> None:
        if self.atual() == "c":
            self.produzir("C -> c")
            self.consumir("c")
        else:
            self.produzir("C -> λ")


def analisar(entrada: str, mostrar_trace: bool = False) -> bool:
    parser = Parser(entrada)
    try:
        trace = parser.parse()
        print(f"{entrada!r}: ACEITA")
        if mostrar_trace:
            for passo, acao in enumerate(trace, start=1):
                print(f"  {passo:02d}. {acao}")
        return True
    except ErroSintatico as erro:
        print(f"{entrada!r}: REJEITADA — {erro}")
        return False


if __name__ == "__main__":
    aceitas = [
        "a[]",
        "a[c]",
        "a[:]",
        "a[c:]",
        "a[:c]",
        "a[c:c]",
        "a[c:][c]",
        "a[a[c:]]",
    ]
    rejeitadas = [
        "",
        "a",
        "a[",
        "a]",
        "a[c::]",
        "a[c]x",
        "a[][]:c:c",  # erro no 6º caractere
    ]

    print("Aceitas:")
    for entrada in aceitas:
        analisar(entrada)

    print("\nRejeitadas:")
    for entrada in rejeitadas:
        analisar(entrada)

    print("\nTrace de a[c:][c]:")
    analisar("a[c:][c]", mostrar_trace=True)
