
from antlr4 import FileStream, CommonTokenStream

from GradeScriptLexer import GradeScriptLexer
from GradeScriptParser import GradeScriptParser

from compiler.ast_builder import ASTBuilder
from compiler.ast_nodes import imprimir_ast


arquivo = "tests/validos/primeiro_teste.grd"

entrada = FileStream(arquivo, encoding="utf-8")

lexer = GradeScriptLexer(entrada)
tokens = CommonTokenStream(lexer)

parser = GradeScriptParser(tokens)

arvore_sintatica = parser.program()

if parser.getNumberOfSyntaxErrors() == 0:

    construtor = ASTBuilder()
    arvore_abstrata = construtor.visit(arvore_sintatica)

    print("\nÁRVORE SINTÁTICA ABSTRATA (AST):\n")

    imprimir_ast(arvore_abstrata)

else:
    print("Não foi possível construir a AST devido a erros sintáticos.")
