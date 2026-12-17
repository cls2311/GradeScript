# Generated from GradeScript.g4 by ANTLR 4.13.2
from antlr4 import *
if "." in __name__:
    from .GradeScriptParser import GradeScriptParser
else:
    from GradeScriptParser import GradeScriptParser

# This class defines a complete generic visitor for a parse tree produced by GradeScriptParser.

class GradeScriptVisitor(ParseTreeVisitor):

    # Visit a parse tree produced by GradeScriptParser#program.
    def visitProgram(self, ctx:GradeScriptParser.ProgramContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by GradeScriptParser#statement.
    def visitStatement(self, ctx:GradeScriptParser.StatementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by GradeScriptParser#variableDeclaration.
    def visitVariableDeclaration(self, ctx:GradeScriptParser.VariableDeclarationContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by GradeScriptParser#type.
    def visitType(self, ctx:GradeScriptParser.TypeContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by GradeScriptParser#assignment.
    def visitAssignment(self, ctx:GradeScriptParser.AssignmentContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by GradeScriptParser#conditional.
    def visitConditional(self, ctx:GradeScriptParser.ConditionalContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by GradeScriptParser#whileLoop.
    def visitWhileLoop(self, ctx:GradeScriptParser.WhileLoopContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by GradeScriptParser#block.
    def visitBlock(self, ctx:GradeScriptParser.BlockContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by GradeScriptParser#functionCall.
    def visitFunctionCall(self, ctx:GradeScriptParser.FunctionCallContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by GradeScriptParser#argumentList.
    def visitArgumentList(self, ctx:GradeScriptParser.ArgumentListContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by GradeScriptParser#expression.
    def visitExpression(self, ctx:GradeScriptParser.ExpressionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by GradeScriptParser#logicalOr.
    def visitLogicalOr(self, ctx:GradeScriptParser.LogicalOrContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by GradeScriptParser#logicalAnd.
    def visitLogicalAnd(self, ctx:GradeScriptParser.LogicalAndContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by GradeScriptParser#equality.
    def visitEquality(self, ctx:GradeScriptParser.EqualityContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by GradeScriptParser#relational.
    def visitRelational(self, ctx:GradeScriptParser.RelationalContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by GradeScriptParser#additive.
    def visitAdditive(self, ctx:GradeScriptParser.AdditiveContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by GradeScriptParser#multiplicative.
    def visitMultiplicative(self, ctx:GradeScriptParser.MultiplicativeContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by GradeScriptParser#unary.
    def visitUnary(self, ctx:GradeScriptParser.UnaryContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by GradeScriptParser#power.
    def visitPower(self, ctx:GradeScriptParser.PowerContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by GradeScriptParser#primary.
    def visitPrimary(self, ctx:GradeScriptParser.PrimaryContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by GradeScriptParser#functionExpression.
    def visitFunctionExpression(self, ctx:GradeScriptParser.FunctionExpressionContext):
        return self.visitChildren(ctx)



del GradeScriptParser