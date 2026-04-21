import functools, time

def withDebug(func):
    def modified_func(*args, **kwargs):
        if "DEBUG" in kwargs:
            kwargs.pop("DEBUG")
            print("*** {}: calling {}".format(time.time(),func.__name__))
            print("    args={} kwargs={}".format(args,kwargs))
            print("    tresult returned={}".format(func(*args)))
        return func(*args)
    return modified_func

@withDebug
def adder(a, b):
    return a + b

print('with debug:', adder(1, 2, DEBUG='Yes'))
print(' no debug:', adder(3, 4))
print('with debug:', adder(5, 6, DEBUG=None))