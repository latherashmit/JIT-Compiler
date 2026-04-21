from ast_nodes import Number, Variable, BinaryOp

def evaluate(node, env):
    if isinstance(node, Number):
        return node.value

    if isinstance(node, Variable):
        return env[node.name]

    if isinstance(node, BinaryOp):
        left = evaluate(node.left, env)
        right = evaluate(node.right, env)

        if node.op == "+":
            return left + right
        elif node.op == "-":
            return left - right
        elif node.op == "*":
            return left * right
        elif node.op == "/":
            return left / right