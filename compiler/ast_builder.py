
from GradeScriptVisitor import GradeScriptVisitor
from compiler.ast_nodes import ASTNode


class ASTBuilder(GradeScriptVisitor):

    def visitProgram(self, ctx):
        return ASTNode(
            "Program",
            children=[self.visit(s) for s in ctx.statement()],
            line=ctx.start.line
        )

    def visitStatement(self, ctx):
        return self.visit(ctx.getChild(0))

    def visitVariableDeclaration(self, ctx):
        return ASTNode(
            "VariableDeclaration",
            children=[self.visit(ctx.expression())],
            line=ctx.start.line,
            attributes={
                "name": ctx.ID().getText(),
                "type": ctx.type_().getText()
            }
        )

    def visitAssignment(self, ctx):
        return ASTNode(
            "Assignment",
            children=[self.visit(ctx.expression())],
            line=ctx.start.line,
            attributes={"name": ctx.ID().getText()}
        )

    def visitConditional(self, ctx):
        blocos = ctx.block()

        filhos = [
            self.visit(ctx.expression()),
            self.visit(blocos[0])
        ]

        if len(blocos) > 1:
            filhos.append(self.visit(blocos[1]))

        return ASTNode(
            "If",
            children=filhos,
            line=ctx.start.line
        )

    def visitWhileLoop(self, ctx):
        return ASTNode(
            "While",
            children=[
                self.visit(ctx.expression()),
                self.visit(ctx.block())
            ],
            line=ctx.start.line
        )

    def visitBlock(self, ctx):
        return ASTNode(
            "Block",
            children=[self.visit(s) for s in ctx.statement()],
            line=ctx.start.line
        )

    def visitFunctionCall(self, ctx):
        argumentos = []

        if ctx.argumentList():
            argumentos = self.visit(ctx.argumentList())

        return ASTNode(
            "FunctionCall",
            value=ctx.getChild(0).getText(),
            children=argumentos,
            line=ctx.start.line
        )

    def visitArgumentList(self, ctx):
        return [self.visit(e) for e in ctx.expression()]

    def visitFunctionExpression(self, ctx):
        return ASTNode(
            "FunctionExpression",
            value="calcular_media",
            children=self.visit(ctx.argumentList()),
            line=ctx.start.line
        )

    def visitExpression(self, ctx):
        return self.visit(ctx.logicalOr())

    def _fold_binary(self, ctx):
        resultado = self.visit(ctx.getChild(0))

        for i in range(1, ctx.getChildCount(), 2):
            operador = ctx.getChild(i).getText()
            direita = self.visit(ctx.getChild(i + 1))

            resultado = ASTNode(
                "BinaryOp",
                value=operador,
                children=[resultado, direita],
                line=ctx.start.line
            )

        return resultado

    def visitLogicalOr(self, ctx):
        return self._fold_binary(ctx)

    def visitLogicalAnd(self, ctx):
        return self._fold_binary(ctx)

    def visitEquality(self, ctx):
        return self._fold_binary(ctx)

    def visitRelational(self, ctx):
        return self._fold_binary(ctx)

    def visitAdditive(self, ctx):
        return self._fold_binary(ctx)

    def visitMultiplicative(self, ctx):
        return self._fold_binary(ctx)

    def visitUnary(self, ctx):
        if ctx.power():
            return self.visit(ctx.power())

        return ASTNode(
            "UnaryOp",
            value=ctx.getChild(0).getText(),
            children=[self.visit(ctx.unary())],
            line=ctx.start.line
        )

    def visitPower(self, ctx):
        esquerda = self.visit(ctx.primary())

        if ctx.unary():
            direita = self.visit(ctx.unary())

            return ASTNode(
                "BinaryOp",
                value="^",
                children=[esquerda, direita],
                line=ctx.start.line
            )

        return esquerda

    def visitPrimary(self, ctx):
        if ctx.functionExpression():
            return self.visit(ctx.functionExpression())

        if ctx.expression():
            return self.visit(ctx.expression())

        valor = ctx.getChild(0).getText()

        if valor.startswith('"'):
            tipo = "StringLiteral"
        elif valor in ("true", "false"):
            tipo = "BooleanLiteral"
        elif valor[0].isdigit():
            tipo = "NumberLiteral"
        else:
            tipo = "Identifier"

        return ASTNode(
            tipo,
            value=valor,
            line=ctx.start.line
        )
