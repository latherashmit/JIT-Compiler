from ast_nodes import Number, BinaryOp

def optimize(node):
    if isinstance(node, BinaryOp):
        node.left = optimize(node.left)
        node.right = optimize(node.right)

        # Constant Folding
        if isinstance(node.left, Number) and isinstance(node.right, Number):
            if node.op == "+":
                return Number(node.left.value + node.right.value)
            elif node.op == "-":
                return Number(node.left.value - node.right.value)
            elif node.op == "*":
                return Number(node.left.value * node.right.value)
            elif node.op == "/":
                return Number(node.left.value / node.right.value)

    return node