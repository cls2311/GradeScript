
from compiler.symbol_table import SymbolTable


class SemanticAnalyzer:

    def __init__(self):
        self.symbols = SymbolTable()
        self.errors = []

    def analyze(self, node):
        method = getattr(self, f"visit_{node.kind}", None)

        if method:
            return method(node)

        return None

    # PROGRAMA
    def visit_Program(self, node):
        for child in node.children:
            self.analyze(child)

    # DECLARAÇÃO DE VARIÁVEIS
    def visit_VariableDeclaration(self, node):
        name = node.attributes["name"]
        var_type = node.attributes["type"]

        if not self.symbols.declare(name, var_type, node.line):
            self.errors.append(
                f"Erro semântico na linha {node.line}: "
                f"variável '{name}' já declarada neste escopo."
            )
            return

        tipo_expressao = self.analyze(node.children[0])

        if tipo_expressao and not self.compatible(
            var_type, tipo_expressao
        ):
            self.errors.append(
                f"Erro semântico na linha {node.line}: "
                f"não é possível atribuir '{tipo_expressao}' "
                f"à variável '{name}' do tipo '{var_type}'."
            )

    # ATRIBUIÇÃO
    def visit_Assignment(self, node):
        name = node.attributes["name"]
        variable = self.symbols.lookup(name)

        if variable is None:
            self.errors.append(
                f"Erro semântico na linha {node.line}: "
                f"variável '{name}' não foi declarada."
            )
            self.analyze(node.children[0])
            return

        tipo_expressao = self.analyze(node.children[0])

        if tipo_expressao and not self.compatible(
            variable["type"], tipo_expressao
        ):
            self.errors.append(
                f"Erro semântico na linha {node.line}: "
                f"tipo incompatível na atribuição à variável '{name}'."
            )

    # IDENTIFICADORES
    def visit_Identifier(self, node):
        variable = self.symbols.lookup(node.value)

        if variable is None:
            self.errors.append(
                f"Erro semântico na linha {node.line}: "
                f"variável '{node.value}' não foi declarada."
            )
            return None

        return variable["type"]

    # LITERAIS
    def visit_NumberLiteral(self, node):
        if "." in node.value:
            return "float"

        return "int"

    def visit_StringLiteral(self, node):
        return "string"

    def visit_BooleanLiteral(self, node):
        return "bool"

    # OPERAÇÕES BINÁRIAS
    def visit_BinaryOp(self, node):
        left = self.analyze(node.children[0])
        right = self.analyze(node.children[1])
        operator = node.value

        if left is None or right is None:
            return None

        if operator in ("+", "-", "*", "/", "%", "^"):

            if left not in ("int", "float") or right not in (
                "int", "float"
            ):
                self.errors.append(
                    f"Erro semântico na linha {node.line}: "
                    f"operação '{operator}' exige valores numéricos."
                )
                return None

            if operator == "/" or "float" in (left, right):
                return "float"

            return "int"

        if operator in (">", "<", ">=", "<=", "==", "!="):
            return "bool"

        if operator in ("&&", "||"):

            if left != "bool" or right != "bool":
                self.errors.append(
                    f"Erro semântico na linha {node.line}: "
                    f"operação lógica '{operator}' exige valores booleanos."
                )

            return "bool"

        return None

    # OPERAÇÕES UNÁRIAS
    def visit_UnaryOp(self, node):
        tipo = self.analyze(node.children[0])

        if node.value == "!":

            if tipo != "bool":
                self.errors.append(
                    f"Erro semântico na linha {node.line}: "
                    "operador '!' exige um valor booleano."
                )

            return "bool"

        if tipo not in ("int", "float"):
            self.errors.append(
                f"Erro semântico na linha {node.line}: "
                f"operador '{node.value}' exige um valor numérico."
            )
            return None

        return tipo

    # EXPRESSÃO DA FUNÇÃO calcular_media
    def visit_FunctionExpression(self, node):
        argumentos = [self.analyze(child) for child in node.children]

        if node.value == "calcular_media":

            if len(argumentos) != 2:
                self.errors.append(
                    f"Erro semântico na linha {node.line}: "
                    "calcular_media exige exatamente dois argumentos."
                )

            for tipo in argumentos:
                if tipo is not None and tipo not in ("int", "float"):
                    self.errors.append(
                        f"Erro semântico na linha {node.line}: "
                        "calcular_media exige argumentos numéricos."
                    )

            return "float"

        return None

    # CHAMADAS DE COMANDOS NATIVOS
   
    def visit_FunctionCall(self, node):
        argumentos = [self.analyze(child) for child in node.children]
        nome = node.value

        if nome == "print":
            return None

        if nome == "calcular_media":
            if len(argumentos) != 2:
                self.errors.append(
                    f"Erro semântico na linha {node.line}: "
                    "calcular_media exige exatamente dois argumentos."
                )

            for tipo in argumentos:
                if tipo is not None and tipo not in ("int", "float"):
                    self.errors.append(
                        f"Erro semântico na linha {node.line}: "
                        "calcular_media exige argumentos numéricos."
                    )

            return None

        if nome in ("mostrar_aprovacao", "mostrar_reprovacao"):
            if len(argumentos) != 1:
                self.errors.append(
                    f"Erro semântico na linha {node.line}: "
                    f"{nome} exige exatamente um argumento."
                )
                return None

            if argumentos[0] is not None and argumentos[0] not in (
                "int", "float"
            ):
                self.errors.append(
                    f"Erro semântico na linha {node.line}: "
                    f"{nome} exige um argumento numérico."
                )

            return None

        return None

    # ESTRUTURA CONDICIONAL
    def visit_If(self, node):
        if node.children:
            tipo = self.analyze(node.children[0])

            if tipo != "bool":
                self.errors.append(
                    f"Erro semântico na linha {node.line}: "
                    "a condição do if deve ser booleana."
                )

        for block in node.children[1:]:
            self.symbols.enter_scope()
            self.analyze(block)
            self.symbols.exit_scope()

    # ESTRUTURA DE REPETIÇÃO
    def visit_While(self, node):
        tipo = self.analyze(node.children[0])

        if tipo != "bool":
            self.errors.append(
                f"Erro semântico na linha {node.line}: "
                "a condição do while deve ser booleana."
            )

        self.symbols.enter_scope()
        self.analyze(node.children[1])
        self.symbols.exit_scope()

    # BLOCO DE INSTRUÇÕES
    def visit_Block(self, node):
        for child in node.children:
            self.analyze(child)

    # COMPATIBILIDADE ENTRE TIPOS
    def compatible(self, expected, received):

        if expected == received:
            return True

        if expected == "float" and received == "int":
            return True

        return False

