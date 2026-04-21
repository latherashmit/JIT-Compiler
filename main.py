# from parser import parse
# from evaluator import evaluate
# from optimizer import optimize
# from ir import generate_ir
# from vm import execute
# from codegen import generate_code

# expr = "3*x + 5"
# env = {"x": 2}

# # Step 1: Parse
# ast = parse(expr)

# # Step 2: Optimize
# opt_ast = optimize(ast)

# # Step 3: Evaluate (baseline)
# print("AST Eval:", evaluate(opt_ast, env))

# # Step 4: IR + VM
# ir = generate_ir(opt_ast)
# print("IR:", ir)
# print("VM Result:", execute(ir, env))

# # Step 5: JIT
# jit_func = generate_code(expr)
# print("JIT Result:", jit_func(2))

from parser import parse
from evaluator import evaluate
from optimizer import optimize
from ir import generate_ir
from vm import execute
from codegen import generate_code
from cache import get_cached, set_cache
import timeit

# Input
expr = "3*x + 5"
env = {"x": 2}

# Step 1: Parse
ast = parse(expr)

# Step 2: Optimize
opt_ast = optimize(ast)

# Step 3: Evaluate (baseline)
print("AST Eval:", evaluate(opt_ast, env))

# Step 4: IR + VM
ir = generate_ir(opt_ast)
print("IR:", ir)
print("VM Result:", execute(ir, env))

# Step 5: JIT with caching + multi-variable support
variables = list(env.keys())

cached = get_cached(expr)

if cached:
    print("Using cached JIT")
    jit_func = cached
else:
    jit_func = generate_code(expr, variables)
    set_cache(expr, jit_func)

print("JIT Result:", jit_func(**env))

# Step 6: Benchmarking
def benchmark():
    n = 10000

    ast_time = timeit.timeit(lambda: evaluate(opt_ast, env), number=n)
    vm_time = timeit.timeit(lambda: execute(ir, env), number=n)
    jit_time = timeit.timeit(lambda: jit_func(**env), number=n)

    print("\n--- Benchmark ---")
    print("AST Eval Time:", ast_time)
    print("VM Time:", vm_time)
    print("JIT Time:", jit_time)

benchmark()