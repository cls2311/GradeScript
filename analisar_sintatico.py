
from antlr4 import FileStream, CommonTokenStream

from GradeScriptLexer import GradeScriptLexer
from GradeScriptParser import GradeScriptParser

from compiler.errors import ErroLexicoListener, ErroSintaticoListener


arquivo = "tests/invalidos/erro_sintatico_2.grd"

entrada = FileStream(arquivo, encoding="utf-8")

lexer = GradeScriptLexer(entrada)

erro_lexico = ErroLexicoListener()
lexer.removeErrorListeners()
lexer.addErrorListener(erro_lexico)

tokens = CommonTokenStream(lexer)

parser = GradeScriptParser(tokens)

erro_sintatico = ErroSintaticoListener()
parser.removeErrorListeners()
parser.addErrorListener(erro_sintatico)

parser.program()

if erro_lexico.erros:
    for erro in erro_lexico.erros:
        print(erro)

if erro_sintatico.erros:
    for erro in erro_sintatico.erros:
        print(erro)

if not erro_lexico.erros and not erro_sintatico.erros:
    print("Programa reconhecido sem erros!")
