
grammar GradeScript;

// REGRA PRINCIPAL
program
    : statement* EOF
    ;

// INSTRUÇÕES
statement
    : variableDeclaration
    | assignment
    | conditional
    | whileLoop
    | functionCall
    ;

// DECLARAÇÃO DE VARIÁVEIS
variableDeclaration
    : type ID '=' expression ';'
    ;

type
    : INT
    | FLOAT
    | STRING
    ;

// ATRIBUIÇÃO
assignment
    : ID '=' expression ';'
    ;

// CONDICIONAL
conditional
    : IF '(' expression ')' block
      (ELSE block)?
    ;

// REPETIÇÃO
whileLoop
    : WHILE '(' expression ')' block
    ;

// BLOCO DE INSTRUÇÕES
block
    : '{' statement* '}'
    ;

// CHAMADA DE FUNÇÕES NATIVAS
functionCall
    : (CALCULAR_MEDIA
      | MOSTRAR_APROVACAO
      | MOSTRAR_REPROVACAO
      | PRINT)
      '(' argumentList? ')' ';'
    ;

argumentList
    : expression (',' expression)*
    ;

// EXPRESSÕES
expression
    : logicalOr
    ;

logicalOr
    : logicalAnd (OR logicalAnd)*
    ;

logicalAnd
    : equality (AND equality)*
    ;

equality
    : relational ((EQUAL | NOT_EQUAL) relational)*
    ;

relational
    : additive ((GREATER | LESS | GREATER_EQUAL | LESS_EQUAL) additive)*
    ;

additive
    : multiplicative ((PLUS | MINUS) multiplicative)*
    ;

multiplicative
    : unary ((MULTIPLY | DIVIDE | MODULO) unary)*
    ;

unary
    : (NOT | MINUS | PLUS) unary
    | power
    ;

power
    : primary (POWER unary)?
    ;

primary
    : NUMBER
    | STRING_LITERAL
    | TRUE
    | FALSE
    | ID
    | functionExpression
    | '(' expression ')'
    ;

functionExpression
    : CALCULAR_MEDIA '(' argumentList ')'
    ;

// TIPOS E PALAVRAS RESERVADAS
INT                 : 'int';
FLOAT               : 'float';
STRING              : 'string';

IF                  : 'if';
ELSE                : 'else';
WHILE               : 'while';

CALCULAR_MEDIA      : 'calcular_media';
MOSTRAR_APROVACAO   : 'mostrar_aprovacao';
MOSTRAR_REPROVACAO  : 'mostrar_reprovacao';
PRINT               : 'print';

TRUE                : 'true';
FALSE               : 'false';

// OPERADORES
POWER               : '^';
PLUS                : '+';
MINUS               : '-';
MULTIPLY            : '*';
DIVIDE              : '/';
MODULO              : '%';

GREATER_EQUAL       : '>=';
LESS_EQUAL          : '<=';
GREATER             : '>';
LESS                : '<';

EQUAL               : '==';
NOT_EQUAL           : '!=';

AND                 : '&&';
OR                  : '||';
NOT                 : '!';

// VALORES E IDENTIFICADORES
NUMBER              : [0-9]+ ('.' [0-9]+)?;
STRING_LITERAL      : '"' (~["\r\n])* '"';
ID                  : [a-zA-Z_] [a-zA-Z_0-9]*;

// ESPAÇOS E COMENTÁRIOS
LINE_COMMENT        : '//' ~[\r\n]* -> skip;
WS                  : [ \t\r\n]+ -> skip;
