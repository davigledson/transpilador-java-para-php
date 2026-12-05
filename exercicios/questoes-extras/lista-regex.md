# Lista — Expressões regulares

**Disciplina:** Compiladores e Paradigmas de Programação — 2026.2

## Contexto

Os nomes de autores em referência bibliográfica são na forma
`XXXXXX, X. X. X…`: sobrenome com pelo menos duas letras, vírgula e um
conjunto de iniciais seguidas de ponto, com pelo menos uma inicial. Sobrenome
e iniciais são letras maiúsculas.

Sufixos podem aparecer no sobrenome (`NETA`, `JÚNIOR`, `FILHO` etc.). Infixos
como `de`, `da` e `e` podem aparecer entre as iniciais; pelos exemplos do
enunciado, o ponto após o infixo é opcional (`da` e `e.`).

A lista de autores é separada por espaço e pode ter quantidade indeterminada.
Também é válido um único autor seguido de `et al.`.

## Definições iniciais do enunciado

```text
SOBRENOME = [A-Z]{2,}
SUFIXO    = (JÚNIOR|FILHO|NETO|NETA)
INICIAL   = [A-Z]\.
INFIXO    = (DE|DA|DO|DAS|DOS|E)\.
AUTOR     = SOBRENOME (SUFIXO)*, (INICIAL | INFIXO)+
LISTA     = AUTOR (AUTOR)* | AUTOR et al.
```

## Exemplos do enunciado

| Aceitos | Não aceitos |
|---|---|
| `SILVA, M. A.` | `A, S.` |
| `ALVES FILHO, S.` | `SILVA` |
| `SOUZA, J. da S. e.` | `Silva, M. A.` |
| `ALVES FILHO, S. SOUZA, J. da. S. e.` | `SILVA M. A.` |
| `SILVA, M. A. et al.` | `SILVA, M` |

## Questões

1. Faça uma expressão regular para reconhecer uma lista de referências de
   autores segundo a especificação. Defina também duas listas de referências,
   uma aceita e outra não aceita.

2. Usando o algoritmo da construção de Thompson, crie um autômato finito não
   determinístico que reconheça cadeias dessa expressão regular. Utilize o
   JFlap para o desenho do diagrama, mostrando o passo a passo da construção.

3. Transforme o autômato finito não determinístico em um autômato finito
   determinístico e mostre o reconhecimento das duas cadeias.

## Ponto extra

Criar um programa, na linguagem de origem escolhida no seminário, que utilize
uma biblioteca de expressão regular e reconheça a expressão criada, com saída
para 4 exemplos corretos e 4 incorretos.

## Solução do ponto extra

Implementado em **Java**, com `java.util.regex.Pattern`.

```text
SOBRENOME = [A-Z]{2,}
SUFIXO    = (?:JÚNIOR|JUNIOR|FILHO|NETO|NETA)
INICIAL   = [A-Z]\.
INFIXO    = (?i:\b(?:de|da|do|das|dos|e)\b)\.?
SEQUENCIA = INICIAL(?:\s+(?:INICIAL|INFIXO))*
AUTOR     = SOBRENOME(?:\s+SUFIXO)*,\s*SEQUENCIA
LISTA     = AUTOR\s+et al\. | AUTOR(?:\s+AUTOR)*
```

Pontos importantes:

- `\s+` separa iniciais, infixos e autores; sem isso, `SILVA, M. A.` não
  casaria.
- `(?i:...)` aceita infixos em minúsculas (`da`, `e`), mas sobrenome e
  iniciais continuam obrigatoriamente maiúsculos.
- `\b` evita que o infixo `e` case com o `e` de `et al.`.
- O ponto do infixo é opcional porque o enunciado mostra `da` sem ponto e
  `e.` com ponto.
- `SEQUENCIA` começa com `INICIAL`, garantindo pelo menos uma inicial.
- A alternativa `et al.` vem antes da lista de autores.

Arquivo: `ReferenciasAutores.java`

```bash
cd exercicios/questoes-extras
javac -encoding UTF-8 ReferenciasAutores.java
java ReferenciasAutores
```

Trecho da saída:

```text
ACEITA  SILVA, M. A.                                     [OK]
ACEITA  ALVES FILHO, S.                                  [OK]
ACEITA  SOUZA, J. da S. e.                               [OK]
ACEITA  ALVES FILHO, S. SOUZA, J. da. S. e.              [OK]

REJEITA A, S.                                            [OK]
REJEITA SILVA                                            [OK]
REJEITA Silva, M. A.                                     [OK]
REJEITA SILVA, M                                         [OK]
```

A saída completa está em `saida-referencias.txt`.
