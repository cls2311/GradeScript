
from antlr4 import FileStream, CommonTokenStream
from antlr4.tree.Trees import Trees

from GradeScriptLexer import GradeScriptLexer
from GradeScriptParser import GradeScriptParser


arquivo = "tests/validos/primeiro_teste.grd"

entrada = FileStream(arquivo, encoding="utf-8")

lexer = GradeScriptLexer(entrada)
tokens = CommonTokenStream(lexer)

parser = GradeScriptParser(tokens)
arvore = parser.program()

print("\nÁRVORE SINTÁTICA DO GRADESCRIPT:\n")
print(Trees.toStringTree(arvore, None, parser))

if parser.getNumberOfSyntaxErrors() == 0:
    print("\nPrograma reconhecido sem erros sintáticos!")
else:
    print("\nForam encontrados erros sintáticos.")
