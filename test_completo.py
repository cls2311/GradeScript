
from antlr4 import FileStream, CommonTokenStream

from GradeScriptLexer import GradeScriptLexer
from GradeScriptParser import GradeScriptParser

from compiler.ast_builder import ASTBuilder
from compiler.interpreter import Interpreter


arquivo = "tests/validos/teste_completo.grd"

entrada = FileStream(arquivo, encoding="utf-8")
lexer = GradeScriptLexer(entrada)
tokens = CommonTokenStream(lexer)

parser = GradeScriptParser(tokens)
arvore = parser.program()

if parser.getNumberOfSyntaxErrors() == 0:

    construtor = ASTBuilder()
    ast = construtor.visit(arvore)

    interpretador = Interpreter()
    interpretador.execute(ast)

else:
    print("Erro sintático no programa.")
