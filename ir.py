from ast_nodes import Number, Variable, BinaryOp

def generate_ir(node, instructions=None):
    if instructions is None:
        instructions = []

    if isinstance(node, Number):
        instructions.append(("LOAD_CONST", node.value))

    elif isinstance(node, Variable):
        instructions.append(("LOAD_VAR", node.name))

    elif isinstance(node, BinaryOp):
        generate_ir(node.left, instructions)
        generate_ir(node.right, instructions)

        if node.op == "+":
            instructions.append(("ADD",))
        elif node.op == "-":
            instructions.append(("SUB",))
        elif node.op == "*":
            instructions.append(("MUL",))
        elif node.op == "/":
            instructions.append(("DIV",))

    return instructions