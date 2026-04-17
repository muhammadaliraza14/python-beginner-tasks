# --------------------------CLASSES and OBJECTS------------------------------

print("\n")

class testClass:
    def __init__(self, age, name):
        self.age = age
        self.name = name

    def greet(self):
        print ("Hello my name is " + self.name)
    
obj = testClass (25, "Ali")
obj.greet()

print("\n")



