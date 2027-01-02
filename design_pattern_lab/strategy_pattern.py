from abc import ABC, abstractmethod


class DiscountStrategy(ABC):
    @abstractmethod
    def apply(self, price):
        pass
    
class NoDiscount(DiscountStrategy):
    def apply(self, price):
        return price
    
class PercentOff(DiscountStrategy):
    def __init__(self, percent):
        self.percent = percent
    
    def apply(self, price):
        return price * (100 - self.percent) // 100
    
class ThresholdOff(DiscountStrategy):
    def __init__(self, threshold, amount):
        self.threshold = threshold
        self.amount = amount
    
    def apply(self, price):
        return price - self.amount if price >= self.threshold else price
    
class Checkout:
    def __init__(self, strategy):
        self.strategy = strategy
    
    def total(self, price):
        return self.strategy.apply(price)

checkout = Checkout(NoDiscount())
print(checkout.total(1200))

checkout = Checkout(PercentOff(20))
print(checkout.total(1000))

checkout = Checkout(ThresholdOff(1200, 200))
print(checkout.total(1200))
