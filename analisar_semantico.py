
from antlr4 import FileStream, CommonTokenStream

from GradeScriptLexer import GradeScriptLexer
from GradeScriptParser import GradeScriptParser

from compiler.ast_builder import ASTBuilder
from compiler.semantic_analyzer import SemanticAnalyzer


arquivo = "tests/invalidos/erros_tipos.grd"

entrada = FileStream(arquivo, encoding="utf-8")
lexer = GradeScriptLexer(entrada)
tokens = CommonTokenStream(lexer)

parser = GradeScriptParser(tokens)
arvore_sintatica = parser.program()

if parser.getNumberOfSyntaxErrors() == 0:

    construtor = ASTBuilder()
    arvore_abstrata = construtor.visit(arvore_sintatica)

    analisador = SemanticAnalyzer()
    analisador.analyze(arvore_abstrata)

    if analisador.errors:
        for erro in analisador.errors:
            print(erro)
    else:
        print("Análise semântica concluída sem erros!")

else:
    print("Não foi possível realizar a análise semântica.")

