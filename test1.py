class Student:
    def __init__(self, id, name, marks):
        self.id = id
        self.name = name
        self.marks = marks

    def get_average(self):
        total = sum(self.marks)
        avg = total / len(self.marks)
        return avg
    
    def display(self):
        print("Name: ", self.name)
        print("ID: ", self.id)
        print("Marks: ", self.marks)
        print("Average: ", self.get_average())


s1 = Student(512, 'Ali', (20, 30, 40))
s1.display()

