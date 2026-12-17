
import sys
from antlr4 import FileStream, CommonTokenStream

from GradeScriptLexer import GradeScriptLexer
from GradeScriptParser import GradeScriptParser

from compiler.errors import ErroLexicoListener, ErroSintaticoListener
from compiler.ast_builder import ASTBuilder
from compiler.semantic_analyzer import SemanticAnalyzer
from compiler.interpreter import Interpreter


def executar_arquivo(arquivo):

    entrada = FileStream(arquivo, encoding="utf-8")

    # ANÁLISE LÉXICA
    lexer = GradeScriptLexer(entrada)

    erro_lexico = ErroLexicoListener()
    lexer.removeErrorListeners()
    lexer.addErrorListener(erro_lexico)

    tokens = CommonTokenStream(lexer)
    tokens.fill()

    if erro_lexico.erros:
        for erro in erro_lexico.erros:
            print(erro)
        return

    # ANÁLISE SINTÁTICA
    parser = GradeScriptParser(tokens)

    erro_sintatico = ErroSintaticoListener()
    parser.removeErrorListeners()
    parser.addErrorListener(erro_sintatico)

    arvore = parser.program()

    if erro_sintatico.erros:
        for erro in erro_sintatico.erros:
            print(erro)
        return

    # CONSTRUÇÃO DA AST
    construtor = ASTBuilder()
    ast = construtor.visit(arvore)

    # ANÁLISE SEMÂNTICA
    analisador = SemanticAnalyzer()
    analisador.analyze(ast)

    if analisador.errors:
        for erro in analisador.errors:
            print(erro)
        return

    # INTERPRETAÇÃO
    interpretador = Interpreter()
    interpretador.execute(ast)


if __name__ == "__main__":

    if len(sys.argv) < 2:
        print("Uso: python main.py <arquivo.grd>")
    else:
        executar_arquivo(sys.argv[1])
