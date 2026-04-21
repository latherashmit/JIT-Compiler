from lark import Lark, Transformer
from ast_nodes import Number, Variable, BinaryOp

grammar = """
?start: expr
?expr: expr "+" term   -> add
     | expr "-" term   -> sub
     | term
?term: term "*" factor -> mul
     | term "/" factor -> div
     | factor
?factor: NUMBER        -> number
       | NAME          -> var
       | "(" expr ")"

%import common.NUMBER
%import common.CNAME -> NAME
%import common.WS
%ignore WS
"""

class ASTTransformer(Transformer):
    def number(self, items):
        return Number(float(items[0]))

    def var(self, items):
        return Variable(str(items[0]))

    def add(self, items):
        return BinaryOp(items[0], "+", items[1])

    def sub(self, items):
        return BinaryOp(items[0], "-", items[1])

    def mul(self, items):
        return BinaryOp(items[0], "*", items[1])

    def div(self, items):
        return BinaryOp(items[0], "/", items[1])

parser = Lark(grammar, parser="lalr", transformer=ASTTransformer())

def parse(expression):
    return parser.parse(expression)