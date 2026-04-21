cache = {}

def get_cached(expr):
    return cache.get(expr)

def set_cache(expr, compiled):
    cache[expr] = compiled