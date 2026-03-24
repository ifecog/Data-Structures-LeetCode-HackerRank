from abc import ABC, abstractmethod

class PriceModel(ABC):
    @abstractmethod
    def calculate(self, data): ...
    
class LinearPriceModel(PriceModel):
    def calculate(self, data):
        return data['a'] * data['x'] + data['b']

class PolynomialPriceModel(PriceModel):
    def calculate(self, data):
        return data['a'] * data['x']**2 + data['b'] * data['x']
    
    
data = {
    'a': 2,
    'x': 2,
    'b': 7
}

linear = PolynomialPriceModel()
print(linear.calculate(data))