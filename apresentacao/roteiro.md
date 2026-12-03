# Roteiro — Transpilador Java → PHP (10 minutos)

Deck: `apresentacao/Transpilador-Java-PHP.pptx`
Prévias: `apresentacao/preview/slide-01.png` … `slide-10.png`
Plano B com saídas reais: `apresentacao/saidas-demo.txt`

## Antes de começar

1. Rode `make check` e deixe o terminal com o resultado visível.
2. Deixe `build/` já gerado (`make project`).
3. Abra o PDF/PPTX e uma aba de terminal lado a lado.
4. Teste a demo uma vez: `./apresentacao/demo.sh` (ou `PAUSA=0 ./apresentacao/demo.sh`).
   O script é para ensaio; durante a fala, use os comandos de cada slide.
5. Se a rede/os projetores falharem, use as saídas capturadas no plano B.
6. Os exemplos dos PDFs antigos foram adaptados e testados com
   `make test-antigos` (13/13). No dia, use os exemplos do roteiro.

Regra de ouro: **não prometer Java inteiro**. A frase que fecha a apresentação é
“um tradutor real, testado com 34 programas”.

## Divisão e cronometragem

| Tempo | Quem | Slides | Assunto |
|---|---|---|---|
| 0:00–2:00 | Davi | 1–3 | Abertura, recapitulação e problema |
| 2:00–3:40 | Bruno | 4–5 | Pipeline e decisões de engenharia |
| 3:40–4:50 | Bruno | 6 | Demo 1 — controle de fluxo |
| 4:50–7:30 | João Heitor | 7–8 | Demo 2 (OOP/coleções) e Demo 3 (Java 21) |
| 7:30–10:00 | Gabriel | 9–10 | Modo projeto, resultados, limites e fechamento |

Se o tempo apertar: pule a execução ao vivo da Demo 1 (slide 6) e mostre só a
saída; mantenha as Demos 2 e 3, que são o diferencial.

---

## Slide 1 — Do Java ao PHP (Davi, 0:00–0:30)

**Objetivo:** abrir com a pergunta, não com arquitetura.

Fala sugerida:

> “Nas últimas apresentações vimos Java, seus tipos e o controle de fluxo.
> Hoje a pergunta é simples: **o mesmo programa roda fora da JVM?**”

Apresente a equipe em uma frase e aponte o número: 34 exemplos, 155 testes,
34/34 no teste diferencial.

## Slide 2 — O que já vimos (Davi, 0:30–1:15)

**Objetivo:** conectar com a turma.

> “Isso não era só teoria: Hello World, tipos, `if`, `switch`, `for` e `while`
> são exatamente os programas que vamos executar em PHP agora.”

Não explique cada card; leia só os títulos e vá para o “antes → agora”.

## Slide 3 — O desafio (Davi, 1:15–2:00)

**Objetivo:** mostrar que traduzir não é trocar palavra-chave.

Escolha dois contrastes:

- Java é estático e nominal; PHP é dinâmico/gradual.
- `String +` em Java não é `+` em PHP para números; arrays e exceções também
  mudam.

Feche com o recorte:

> “Não é Java completo. É um recorte: Java de console e OOP; fora Spring,
> threads e reflection completa.”

Transição para o Bruno: “Como essa tradução é feita?”

## Slide 4 — Cinco etapas (Bruno, 2:00–2:50)

**Objetivo:** mostrar as fases clássicas sem virar aula de compiladores.

Percorra da esquerda para a direita em uma frase por caixa:

> “O código Java vira tokens, os tokens viram AST, a AST ganha tipos, o codegen
> emite PHP e o runtime fecha a conta.”

Destaque a faixa da AST tipada: é a representação intermediária entre o parser
e o codegen, com linha/coluna em cada nó.

## Slide 5 — Três decisões (Bruno, 2:50–3:40)

**Objetivo:** dar concretude de engenharia.

- **TYPEID:** sem a passada que marca nomes de classes, `Conta c` e `contas[i]`
  são ambíguos para o parser.
- **AST tipada:** é o que permite erro com `arquivo:linha:coluna`.
- **Runtime:** `JString`, `JArrayList`, `JOptional`; no modo projeto,
  `namespace`/`use` e autoloader.

Mostre uma linha da tabela: System.out.println vira JSystem::println porque o PHP
não tem a classe System. O runtime recria o comportamento esperado.

## Slide 6 — Demo 1 (Bruno, 3:40–4:50)

**Objetivo:** primeira prova ao vivo. É o `switch` clássico da apresentação
anterior.

```bash
java examples/Escolhas.java
make demo FILE=examples/Escolhas.java
```

O que dizer enquanto roda:

> “A saída do Java e a do PHP são comparadas linha a linha. O `OK` é o teste
> diferencial passando, não uma execução manual.”

Se o tempo estiver curto, rode só `make demo`.

## Slide 7 — Demo 2 (João Heitor, 4:50–6:10)

**Objetivo:** provar OOP, herança e coleções.

```bash
java examples/BancoLista.java
make demo FILE=examples/BancoLista.java
```

Aponte no código: `List<Conta>`, `new ArrayList<>()`, `ContaCorrente extends
Conta`, `for (Conta c : contas)`. A saída tem três contas e `Total: 680.0`.

> “O mesmo loop, o mesmo polimorfismo e o mesmo `ArrayList` sobrevivem à
> tradução.”

## Slide 8 — Demo 3 (João Heitor, 6:10–7:30)

**Objetivo:** mostrar que o projeto foi além do Java básico.

```bash
java examples/SwitchPatterns.java
make demo FILE=examples/SwitchPatterns.java
```

Aponte os três recursos:

- `case Circulo c when c.raio() > 1` — pattern com guard.
- `case null` — tratado explicitamente.
- `String nome = switch (...)` — switch como expressão.

> “Isso é Java 21, não um subconjunto de Java 8. O codegen reduz para `if`/`else`
> e o PHP executa a mesma lógica.”

Mencione em uma frase: records, sealed e `List.of`/`Optional` também estão
cobertos e testados.

## Slide 9 — Modo projeto (Gabriel, 7:30–8:50)

**Objetivo:** sair do arquivo solto e provar que é um projeto.

```bash
make project
php build/project/php/run.php
```

Mostre a árvore: `package app`, `package model`, exceção customizada. Explique
`package → namespace`, `import → use`; o bootstrap registra o autoloader e o
`run.php` chama `app\Main`.

Feche com os números:

> “34 exemplos, 155 testes unitários, 34/34 no diff e o projeto multi-arquivo
> passando no mesmo `make check`.”

## Slide 10 — Limites e fechamento (Gabriel, 8:50–10:00)

**Objetivo:** honestidade + convite a perguntas.

Leia só os limites que importam para a banca: sem Spring/JPA/Lombok, sem
reflection completa, sem threads, sem Java 21 completo.

> “O recorte para no console e na OOP. O que está dentro passa em make check:
> 34 exemplos, 155 testes e um projeto multi-arquivo.”

Agradeça e abra para perguntas. Se sobrar tempo, volte ao slide 9 e mostre o
`run.php` gerado.

---

## Perguntas prováveis (e respostas curtas)

- **“Por que não gerar direto para PHP sem AST?”** Porque precisamos de tipos,
  escopos e herança para preservar semântica; a AST tipada é a IR.
- **“Por que PLY e não ANTLR?”** PLY é lex/yacc em Python, sem geração de
  código externo; deixa lexer, parser e AST no mesmo projeto didático.
- **“Cobre Java inteiro?”** Não. O escopo está em `docs/escopo.md`; o que está
  coberto é validado por teste diferencial.
- **“Os exemplos das apresentações antigas rodam?”** Os originais eram
  trechos/imagens. As versões executáveis estão em
  `apresentacao/exemplos-anteriores/` e passam 13/13 com `make test-antigos`.
  O literal `int[] x = {1, 2, 3}` não é suportado; use `new int[n]`.
- **“Por que `JString`/`JSystem` se o PHP tem `.` e `echo`?”** Porque Java
  imprime `null` como `"null"`, `true` como `"true"` e `1.0` como `"1.0"`.
  Com `.`/`echo` direto a saída muda e o diff quebra. Não é biblioteca externa:
  são ~137 linhas do runtime do projeto.
- **“`Double` e `double` não deveriam ser iguais?”** Não. `double` é primitivo
  e vira `float`; `Double` é objeto, pode ser `null` e tem métodos. O projeto
  não suporta `Double` como tipo, só `parseDouble`/`toString`.
- **“O PHP gerado é idiomático?”** Não é a proposta. Ele preserva o
  comportamento do Java para permitir o teste diferencial; usar `.`/`echo`
  seria mais idiomático, mas mudaria a saída em vários casos.
- **“O PHP gerado é legível?”** Sim, é a proposta: lowering explícito e runtime
  pequeno, em vez de um interpretador Java disfarçado.
- **“Quanto código?”** ~7,3 mil linhas no transpilador e ~970 no runtime PHP.

## Plano B

Se a demo falhar:

1. Abra `apresentacao/saidas-demo.txt` e mostre a saída capturada.
2. Mostre `build/` já gerado (`build/project/php/run.php`).
3. Use o slide 9 com os números do `make check`.

Nunca debug ao vivo por mais de 20 segundos: diga “a saída está capturada” e
siga o roteiro.
