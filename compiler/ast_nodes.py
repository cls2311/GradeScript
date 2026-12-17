
class ASTNode:

    def __init__(self, kind, value=None, children=None,
                 line=None, attributes=None):

        self.kind = kind
        self.value = value
        self.children = children if children is not None else []
        self.line = line
        self.attributes = attributes if attributes is not None else {}


def imprimir_ast(node, nivel=0):

    indentacao = "  " * nivel

    descricao = node.kind

    if node.value is not None:
        descricao += f": {node.value}"

    if node.attributes:
        descricao += f" {node.attributes}"

    print(indentacao + descricao)

    for filho in node.children:
        imprimir_ast(filho, nivel + 1)
