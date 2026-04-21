# def generate_code(expression):
#     code = f"""
# def jit_func(x):
#     return {expression}
# """
#     namespace = {}
#     exec(code, namespace)
#     return namespace["jit_func"]

def generate_code(expression, variables):
    args = ", ".join(variables)

    code = f"""
def jit_func({args}):
    return {expression}
"""
    namespace = {}
    exec(code, namespace)
    return namespace["jit_func"]