from abc import ABC, abstractmethod


class Animal(ABC):
    @abstractmethod
    def speak(self):
        pass

class _Dog(Animal):
    def speak(self):
        return 'woof!'
    
class _Cat(Animal):
    def speak(self):
        return 'meow!'

class AnimalFactory:
    @staticmethod
    def create_animal(animal_type):
        if animal_type == 'dog':
            return _Dog()
        elif animal_type == 'cat':
            return _Cat()
        else:
            raise ValueError('Unknown animal type')

# 客戶端只需要知道 Factory，不需要直接 import Dog 或 Cat
pet = AnimalFactory.create_animal('dog')
print(pet.speak())