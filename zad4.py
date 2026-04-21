import functools

def deprecated(new_function):
    def decorator(func):
        @functools.wraps(func)
        def modified_func(*args, **kwargs):
            print("!!! {} is deprecated, use {} instead !!!".format(func.__name__,new_function))
            return func(*args, **kwargs)
        return modified_func 
    return decorator

            

@deprecated('goodAdd')
def badAdd(a, b):
    return a + b

@deprecated('awesomeFun')
def patheticFun(*, a, b):
    return a * b

c = badAdd(1, 7)
print(f'{c=}')

d = patheticFun(a=3, b=7)
print(f'{d=}')
