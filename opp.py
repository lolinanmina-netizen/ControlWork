# task 1
class Person:
    def __init__(self, name, age):
        self.name = name
        self._age = age

    def set_age (self,age):
       if age <0:
         print('невозможный возраст')
       else:
          self._age = age

    def get_age(self):
        return self._age
p=Person('Ann ', 67 )
p.get_age()
print(p.get_age())
p.set_age(-89)
print(p.set_age(29))
# task 2
class Animal:
     def __init__(self,name):
         self.name = name
     def speak(self):
        return 'i am an animal'
class Dog(Animal):
    def speak(self):
        return 'Woof'
class Cat(Animal):
    def speak(self):
        return ('Meow')
dog = Dog('Buddy -')
cat =Cat('Kittty -')
print(dog.name, dog.speak())
print(cat.name, cat.speak())


