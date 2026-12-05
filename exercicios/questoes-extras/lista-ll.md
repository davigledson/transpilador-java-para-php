# Lista — Análise sintática

**Disciplina:** Compiladores e Paradigmas de Programação — 2026.2

## Gramática

```text
S → S [ A ] | a [ A ]
A → B | S
B → C : C | C
C → c | λ
```

O enunciado também apresenta a linha `S → A | B`. Ela não aparece na tabela
da questão 3 e não foi usada no ponto extra; a solução segue a gramática
transformada da questão 1.

## Questões

1. Verifique e remova as ambiguidades de recursão à esquerda e fatoração à
   esquerda.

2. Construa os conjuntos `NULLABLE`, `FIRST` e `FOLLOW`.

3. Construa a tabela LL de análise sintática descendente e diga se ela é ou
   não LL(1).

4. Crie duas expressões de exemplo, cada uma com pelo menos 8 caracteres,
   sendo a primeira aceita e a segunda com um erro no 6º caractere. Mostre o
   processo de reconhecimento usando a tabela criada.

## Ponto extra

Criar um analisador descendente recursivo, na linguagem do trabalho, tendo como
base a tabela LL construída.

## Solução do ponto extra

Gramática após remover a recursão à esquerda e fatorar:

```text
S  → a [ A ] S'
S' → [ A ] S' | λ
A  → a [ A ] S' | B
B  → C : C | C
C  → c | λ
```

A gramática **não é LL(1)**: existe conflito em `M[B, c]`, pois `B` pode
derivar `C : C` ou apenas `C`. O analisador em `analisador_ll.py` usa
backtracking somente nesse ponto: tenta `B → C : C`; se não houver `:`, volta
e tenta `B → C`. O restante segue a tabela LL(1).

Arquivo: `analisador_ll.py`

```bash
python3 exercicios/questoes-extras/analisador_ll.py
```

Trecho da saída:

```text
'a[c:][c]': ACEITA
'a[][]:c:c': REJEITADA — posição 6: esperava '$', encontrou ':'
```

O trace completo de `a[c:][c]` está em `saida-analisador-ll.txt`.
