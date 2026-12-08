from abc import ABC, abstractmethod

class Parent(ABC):

    @abstractmethod
    def show(self):
        pass


class Child(Parent):

    def show(self):
        print("Hello Python")


obj = Child()
obj.show()