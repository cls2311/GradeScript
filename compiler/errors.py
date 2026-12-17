
from antlr4.error.ErrorListener import ErrorListener


class ErroLexicoListener(ErrorListener):

    def __init__(self):
        super().__init__()
        self.erros = []

    def syntaxError(self, recognizer, offendingSymbol, line,
                    column, msg, e):

        erro = (
            f"Erro léxico na linha {line}, "
            f"coluna {column}: {msg}"
        )

        self.erros.append(erro)

class ErroSintaticoListener(ErrorListener):

    def __init__(self):
        super().__init__()
        self.erros = []

    def syntaxError(self, recognizer, offendingSymbol, line,
                    column, msg, e):

        erro = (
            f"Erro sintático na linha {line}, "
            f"coluna {column}: {msg}"
        )

        self.erros.append(erro)
