
from antlr4 import FileStream
from GradeScriptLexer import GradeScriptLexer

from compiler.errors import ErroLexicoListener


arquivo = "tests/invalidos/erro_lexico.grd"

entrada = FileStream(arquivo, encoding="utf-8")

lexer = GradeScriptLexer(entrada)

listener = ErroLexicoListener()

lexer.removeErrorListeners()
lexer.addErrorListener(listener)

lexer.getAllTokens()

if listener.erros:
    for erro in listener.erros:
        print(erro)
else:
    print("Análise léxica concluída sem erros!")

