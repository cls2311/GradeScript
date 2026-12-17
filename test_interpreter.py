
from antlr4 import FileStream, CommonTokenStream

from GradeScriptLexer import GradeScriptLexer
from GradeScriptParser import GradeScriptParser

from compiler.ast_builder import ASTBuilder
from compiler.interpreter import Interpreter


arquivo = "tests/validos/teste_interpretador.grd"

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

    print("Execução concluída!")
    print("Nota:", interpretador.environment.get("nota"))
    print("Idade:", interpretador.environment.get("idade"))

else:
    print("Erro sintático no programa.")
