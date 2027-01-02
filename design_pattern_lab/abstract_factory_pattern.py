from abc import ABC, abstractmethod


class Animal(ABC):
    @abstractmethod
    def speak(self):
        pass

class Food(ABC):
    @abstractmethod
    def name(self):
        pass

class _Dog(Animal):
    def speak(self):
        return 'woof!'

class _DogFood(Food):
    def name(self):
        return 'dog food'

class _Cat(Animal):
    def speak(self):
        return 'meow!'

class _CatFood(Food):
    def name(self):
        return 'cat food'

class PetFactory(ABC):
    @abstractmethod
    def create_animal(self):
        pass
    
    @abstractmethod
    def create_food(self):
        pass

class DogFactory(PetFactory):
    def create_animal(self):
        return _Dog()
    
    def create_food(self):
        return _DogFood()

class CatFactory(PetFactory):
    def create_animal(self):
        return _Cat()
    
    def create_food(self):
        return _CatFood()

def feed(factory):
    pet = factory.create_animal()
    food = factory.create_food()
    
    print(f'{pet.speak()} eats {food.name()}' )

feed(DogFactory())
feed(CatFactory())
