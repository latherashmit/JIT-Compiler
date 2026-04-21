def execute(instructions, env):
    stack = []

    for instr in instructions:
        op = instr[0]

        if op == "LOAD_CONST":
            stack.append(instr[1])

        elif op == "LOAD_VAR":
            stack.append(env[instr[1]])

        elif op == "ADD":
            b, a = stack.pop(), stack.pop()
            stack.append(a + b)

        elif op == "SUB":
            b, a = stack.pop(), stack.pop()
            stack.append(a - b)

        elif op == "MUL":
            b, a = stack.pop(), stack.pop()
            stack.append(a * b)

        elif op == "DIV":
            b, a = stack.pop(), stack.pop()
            stack.append(a / b)

    return stack[0]