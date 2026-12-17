
from compiler.environment import Environment


class Interpreter:

    def __init__(self):
        self.environment = Environment()

    def execute(self, node):
        method = getattr(self, f"execute_{node.kind}", None)

        if method:
            return method(node)

        return None

    def execute_Program(self, node):
        for child in node.children:
            self.execute(child)

    def execute_VariableDeclaration(self, node):
        name = node.attributes["name"]
        value = self.evaluate(node.children[0])

        self.environment.declare(name, value)

    def execute_Assignment(self, node):
        name = node.attributes["name"]
        value = self.evaluate(node.children[0])

        if not self.environment.assign(name, value):
            raise NameError(
                f"Variável '{name}' não encontrada."
            )

    def evaluate(self, node):
        method = getattr(self, f"evaluate_{node.kind}", None)

        if method:
            return method(node)

        return None

    def evaluate_NumberLiteral(self, node):
        if "." in node.value:
            return float(node.value)

        return int(node.value)

    def evaluate_StringLiteral(self, node):
        return node.value[1:-1]

    def evaluate_BooleanLiteral(self, node):
        return node.value == "true"

    def evaluate_Identifier(self, node):
        return self.environment.get(node.value)


    def evaluate_BinaryOp(self, node):
        left = self.evaluate(node.children[0])
        right = self.evaluate(node.children[1])

        operator = node.value

        if operator == "+":
            return left + right

        elif operator == "-":
            return left - right

        elif operator == "*":
            return left * right

        elif operator == "/":
            return left / right

        elif operator == "%":
            return left % right

        elif operator == "^":
            return left ** right

        elif operator == ">":
            return left > right

        elif operator == "<":
            return left < right

        elif operator == ">=":
            return left >= right

        elif operator == "<=":
            return left <= right

        elif operator == "==":
            return left == right

        elif operator == "!=":
            return left != right

        elif operator == "&&":
            return left and right

        elif operator == "||":
            return left or right

        raise ValueError(f"Operador desconhecido: {operator}")

    def execute_Block(self, node):
        for child in node.children:
            self.execute(child)

    def execute_If(self, node):
        condition = self.evaluate(node.children[0])

        if condition:
            self.environment.enter_scope()
            self.execute(node.children[1])
            self.environment.exit_scope()

        elif len(node.children) > 2:
            self.environment.enter_scope()
            self.execute(node.children[2])
            self.environment.exit_scope()

    def execute_While(self, node):
        while self.evaluate(node.children[0]):
            self.environment.enter_scope()
            self.execute(node.children[1])
            self.environment.exit_scope()

    def evaluate_UnaryOp(self, node):
        value = self.evaluate(node.children[0])

        if node.value == "-":
            return -value

        elif node.value == "+":
            return +value

        elif node.value == "!":
            return not value

        raise ValueError(f"Operador desconhecido: {node.value}")

    def execute_FunctionCall(self, node):
        argumentos = [
            self.evaluate(child) for child in node.children
        ]

        if node.value == "print":
            print(*argumentos)

        elif node.value == "mostrar_aprovacao":
            print("Aluno aprovado! Média:", argumentos[0])

        elif node.value == "mostrar_reprovacao":
            print("Aluno reprovado! Média:", argumentos[0])

        else:
            raise ValueError(
                f"Comando desconhecido: {node.value}"
            )

    def evaluate_FunctionExpression(self, node):
        argumentos = [
            self.evaluate(child) for child in node.children
        ]

        if node.value == "calcular_media":
            if len(argumentos) != 2:
                raise ValueError(
                    "calcular_media exige exatamente dois argumentos."
                )

            return sum(argumentos) / 2

        raise ValueError(
            f"Função desconhecida: {node.value}"
        )
