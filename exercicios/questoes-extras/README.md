# Questões extras — Compiladores e Paradigmas 2026.2

Pasta com os enunciados das duas listas e as soluções dos pontos extras.

## Conteúdo

| Arquivo | O que é |
|---|---|
| `lista-ll.md` | Lista de análise sintática (gramática, questões 1–4 e ponto extra). |
| `analisador_ll.py` | Ponto extra: analisador descendente recursivo em Python. |
| `saida-analisador-ll.txt` | Saída real do analisador (aceitas, rejeitadas e trace). |
| `lista-regex.md` | Lista de expressões regulares (contexto, questões 1–3 e ponto extra). |
| `ReferenciasAutores.java` | Ponto extra: reconhecimento de referências com `java.util.regex`. |
| `saida-referencias.txt` | Saída real do programa Java. |

## Como rodar

### Analisador LL

```bash
python3 exercicios/questoes-extras/analisador_ll.py
```

### Referências em Java

```bash
cd exercicios/questoes-extras
javac -encoding UTF-8 ReferenciasAutores.java
java ReferenciasAutores
```

O `-encoding UTF-8` é necessário por causa de `JÚNIOR`.

## Resultado

- Analisador LL: aceita as cadeias válidas, rejeita `a[][]:c:c` na posição 6 e mostra o trace de `a[c:][c]`.
- Referências: 4 exemplos corretos aceitos, 4 incorretos rejeitados, e os demais casos do enunciado também conferem.
