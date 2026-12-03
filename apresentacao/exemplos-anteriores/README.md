# Exemplos das apresentações anteriores

Os PDFs `Java-Visao-Geral-Relampago.pptx.pdf` e
`Tipos-de-Dados-Primitivos-e-Compostos.pptx.pdf` mostram os exemplos como
imagens/trechos, não como arquivos `.java`. Esta pasta contém versões
executáveis desses trechos para testar o transpilador.

As adaptações são mínimas e estão anotadas no topo de cada arquivo: envolver
o trecho em uma classe com `main`, adicionar `println` para observar a saída e
remover o que está fora do escopo (por exemplo, `BigDecimal`).

## Mapa slide → arquivo

| Slide | Arquivo | Adaptação |
|---|---|---|
| Hello World em Java | `HelloWorld.java` | Código completo do slide. |
| Tipos de dados: primitivos e compostos | `Primitivos.java` | Trecho envolvido em `main`; `println` adicionado; array preenchido índice por índice (o literal `{1,2,3}` não é suportado). |
| Exemplo de tipos compostos | `ExemploTipos.java` | Array preenchido índice por índice (o literal `{1,2,3}` não é suportado). |
| Ponto flutuante, arrays e coleções | `PontoFlutuante.java` | Trecho envolvido em `main`; `BigDecimal` removido (fora do escopo); `println` adicionado. |
| Referências compartilhadas | `ReferenciasCompartilhadas.java` | `main` extraído para a classe; restante igual. |
| Exemplo: escopos na prática | `Escopo.java` | `main` adicionado para chamar `metodo()`. |
| Palavras-chave: exemplo de uso | `PalavrasChave.java` | Classe renomeada de `Exemplo` para `PalavrasChave`. |
| Expressões: exemplos práticos | `Expressoes.java` | Trecho envolvido em `main`; `println` adicionado. |
| if / else if / else | `Condicional.java` | Fragmentos combinados em um programa; `println` já existia. |
| switch tradicional e switch expression | `SwitchDia.java` | Fragmentos combinados em um programa. |
| for / for each | `Lacos.java` | Fragmentos combinados; array preenchido índice por índice; `println` adicionado ao for-each. |
| while / do while | `WhileDoWhile.java` | Fragmentos completados com contador e `println`. |
| break / continue / return | `DesvioFluxo.java` | Método `dividir` e `main` reunidos na mesma classe. |

## Resultado

```text
13/13 caso(s) OK
```

A saída completa está em `saida-testes.txt`.

O teste encontrou uma diferença real de sintaxe: o subconjunto aceita
`new int[n]`, mas **não aceita o literal `int[] x = {1, 2, 3}`**. Por isso os
três arquivos com array foram adaptados para criar e preencher índice por
índice. `BigDecimal` também ficou de fora porque já está fora do escopo.

Os cartões de constantes (`final int MAX`, `Integer.MAX_VALUE`,
`Double.MIN_VALUE`) não entraram como programas: `final` local não é suportado
e os valores/formatação de `Integer.MAX_VALUE` e `Double.MIN_VALUE` divergem
do Java em PHP de 64 bits.

## Rodar

```bash
make test-antigos
```

Ou diretamente:

```bash
.venv/bin/python scripts/diff_test.py apresentacao/exemplos-anteriores/*.java
```

Cada arquivo é compilado e executado em Java, transpilado para PHP e comparado
linha a linha. Esses exemplos são separados dos 34 do `make check` para não
alterar os números do relatório e do deck.
