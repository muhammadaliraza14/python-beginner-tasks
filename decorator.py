#Decorators

def make_decorator(func):
    def innner_func():
        print("I got decorated")
        func()
    return innner_func

@make_decorator
def simple_func():
    print("It is a simple Function")

#decor = make_decorator(simple_func)
#decor()

simple_func()