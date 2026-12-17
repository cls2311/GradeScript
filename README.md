# GradeScript

## 1. Apresentação

O GradeScript é uma linguagem de domínio específico (DSL — Domain-Specific Language) desenvolvida para auxiliar no gerenciamento de notas e resultados acadêmicos.

O projeto foi desenvolvido como atividade prática da disciplina de Compiladores, com o objetivo de aplicar conceitos de construção de linguagens de programação, análise léxica, análise sintática, análise semântica, construção de árvores sintáticas abstratas e interpretação de código.

## 2. Objetivo

O objetivo do GradeScript é permitir a criação de pequenos programas voltados ao cálculo de médias escolares e à verificação de aprovação ou reprovação de alunos.

A linguagem busca oferecer uma sintaxe simples e recursos suficientes para representar operações comuns relacionadas ao contexto acadêmico.

## 3. Funcionalidades

O GradeScript possui os seguintes recursos:

- Declaração e atribuição de variáveis.
- Tipos primitivos: `int`, `float` e `string`.
- Operações aritméticas, relacionais, de igualdade e lógicas.
- Estruturas condicionais: `if` e `else`.
- Estrutura de repetição: `while`.
- Exibição de informações utilizando `print`.
- Cálculo de médias com `calcular_media`.
- Exibição de mensagens de aprovação com `mostrar_aprovacao`.
- Exibição de mensagens de reprovação com `mostrar_reprovacao`.
- Identificação de erros léxicos, sintáticos e semânticos.

## 4. Sintaxe da linguagem

### 4.1. Declaração de variáveis

As variáveis devem ser declaradas informando seu tipo, nome e valor inicial.

Exemplos:

```text
int idade = 20;
float nota = 8.5;
string aluno = "Joao";
```

Os tipos disponíveis são:

- `int`: utilizado para armazenar números inteiros.
- `float`: utilizado para armazenar números reais.
- `string`: utilizado para armazenar cadeias de caracteres.

### 4.2. Atribuição

Uma variável previamente declarada pode receber um novo valor por meio de uma atribuição.

```text
float nota = 7.0;
nota = 9.0;
```

### 4.3. Operadores

O GradeScript oferece diferentes operadores para a construção de expressões.

**Operadores aritméticos:**

| Operador | Operação |
|---|---|
| `+` | Adição |
| `-` | Subtração |
| `*` | Multiplicação |
| `/` | Divisão |
| `%` | Módulo (resto da divisão) |
| `^` | Exponenciação |

**Operadores relacionais:**

| Operador | Operação |
|---|---|
| `>` | Maior que |
| `<` | Menor que |
| `>=` | Maior ou igual |
| `<=` | Menor ou igual |

**Operadores de igualdade:**

| Operador | Operação |
|---|---|
| `==` | Igualdade |
| `!=` | Diferença |

**Operadores lógicos:**

| Operador | Operação |
|---|---|
| `&&` | E lógico |
| `||` | OU lógico |
| `!` | Negação lógica |

Exemplo:

```text
float resultado = 5.0 + 3.0 * 2.0;

if (resultado >= 7.0 && resultado <= 15.0) {
    print("Resultado dentro do intervalo.");
}
```

### 4.4. Estruturas condicionais

A estrutura `if/else` permite executar diferentes blocos de instruções de acordo com uma condição.

Exemplo:

```text
float nota = 8.5;

if (nota >= 7.0) {
    print("Aprovado");
} else {
    print("Reprovado");
}
```

### 4.5. Estrutura de repetição

A estrutura `while` executa um bloco de instruções enquanto sua condição for verdadeira.

Exemplo:

```text
int contador = 0;

while (contador < 3) {
    print(contador);
    contador = contador + 1;
}
```

### 4.6. Funções e comandos nativos

O GradeScript possui três comandos específicos para o domínio acadêmico:

- `calcular_media(nota1, nota2)`: recebe duas notas numéricas, calcula a média aritmética e retorna um valor do tipo `float`.
- `mostrar_aprovacao(media)`: exibe uma mensagem informando a aprovação do aluno.
- `mostrar_reprovacao(media)`: exibe uma mensagem informando a reprovação do aluno.

Além desses comandos, a linguagem possui a instrução genérica `print()`, utilizada para exibir informações na saída do programa.

Exemplo:

```text
float nota1 = 8.0;
float nota2 = 6.0;

float media = calcular_media(nota1, nota2);

print("Media do aluno:");
print(media);

if (media >= 7.0) {
    mostrar_aprovacao(media);
} else {
    mostrar_reprovacao(media);
}
```

Neste exemplo, a média mínima de aprovação adotada é 7.0. A verificação é realizada por meio da estrutura condicional.

### 4.7. Comentários

Comentários de linha única podem ser escritos utilizando `//`. O conteúdo após esse símbolo é ignorado pelo compilador.

```text
// Declaração da nota do aluno
float nota = 8.5;
```

### 4.8. Regras gerais

- As instruções devem terminar com ponto e vírgula (`;`).
- Os blocos de código devem ser delimitados por chaves (`{}`).
- As strings devem utilizar aspas duplas.
- Os identificadores devem começar com uma letra ou sublinhado (`_`).
- Os valores booleanos `true` e `false` podem ser utilizados em expressões.
- As palavras reservadas não devem ser utilizadas como identificadores.

## 5. Gramática da linguagem

A gramática do GradeScript foi desenvolvida utilizando ANTLR4, por meio de um arquivo `.g4`.

As principais regras gramaticais são:

| Regra | Descrição |
|---|---|
| `program` | Representa o programa completo. |
| `statement` | Define uma instrução da linguagem. |
| `variableDeclaration` | Define a declaração de variáveis. |
| `assignment` | Define a atribuição de valores. |
| `conditional` | Define estruturas condicionais. |
| `whileLoop` | Define estruturas de repetição. |
| `block` | Representa um bloco de instruções. |
| `functionCall` | Define chamadas de comandos nativos. |
| `expression` | Define expressões e operações. |
| `primary` | Define os elementos básicos de uma expressão. |

A gramática também estabelece a precedência dos operadores, permitindo que expressões sejam interpretadas na ordem adequada.

## 6. Etapas de processamento

O processamento de um programa GradeScript é dividido nas seguintes etapas:

1. **Análise léxica:** identifica os tokens da linguagem e detecta caracteres inválidos.
2. **Análise sintática:** verifica se a sequência de tokens respeita as regras gramaticais.
3. **Construção da AST:** transforma a árvore sintática gerada pelo ANTLR em uma Árvore Sintática Abstrata (AST), simplificando a representação do programa.
4. **Análise semântica:** verifica declarações de variáveis, utilização de identificadores, escopos e compatibilidade de tipos.
5. **Interpretação:** percorre a AST e executa as instruções do programa.

Caso sejam encontrados erros léxicos, sintáticos ou semânticos, a execução é interrompida e as mensagens correspondentes são apresentadas ao usuário.

## 7. Tecnologias utilizadas

O projeto utiliza as seguintes tecnologias:

- **Python 3:** implementação das etapas de processamento e interpretação.
- **ANTLR4 4.13.2:** geração do analisador léxico e sintático.
- **Java JDK:** execução da ferramenta ANTLR4.
- **VS Code:** ambiente de desenvolvimento.

## 8. Estrutura do projeto

A organização dos arquivos está dividida da seguinte maneira:

```text
GradeScript/
│
├── ferramentas/
│   └── antlr-4.13.2-complete.jar
│
├── generated/
│   ├── GradeScriptLexer.py
│   ├── GradeScriptParser.py
│   └──
