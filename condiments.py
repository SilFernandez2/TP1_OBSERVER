from abc import ABC, abstractmethod
from beverages import Beverage
from size import Size

# --- Decorador abstracto ---
class CondimentDecorator(Beverage, ABC):
  """
  Hereda de Beverage para ser tratable como bebida. 
  Envuelve una Beverage interna (composición)
  """
    def __init__(self, beverage: Beverage):
        self._beverage = beverage


    @abstractmethod
    def get_description(self) -> str:
        pass

    def get_size(self) -> Size:

        return self._beverage.get_size()

    def set_size(self, size : Size):

      self._beverage.set_size(size)

      return self


# --- Decoradores concretos --- hacemos BASE*factor del size en cada condimento

class Milk(CondimentDecorator):
    BASE = 0.15

    def get_description(self) -> str:
        return f"{self._beverage.get_description()}, Leche"

    def cost(self) -> float:
        return self._beverage.cost() + self.BASE * self.get_size().factor

class Mocha(CondimentDecorator):
    BASE = 0.25

    def get_description(self) -> str:
        return f"{self._beverage.get_description()}, Mocha"

    def cost(self) -> float:
        return self._beverage.cost() + self.BASE * self.get_size().factor

class Soy(CondimentDecorator):
    BASE = 0.15

    def get_description(self) -> str:
        return f"{self._beverage.get_description()}, Soja"

    def cost(self) -> float:
        return self._beverage.cost() + self.BASE * self.get_size().factor

class Whip(CondimentDecorator):
    BASE = 0.15

    def get_description(self) -> str:
        return f"{self._beverage.get_description()}, Crema"

    def cost(self) -> float:
        return self._beverage.cost() + self.BASE * self.get_size().factor

class Caramel(CondimentDecorator):
    BASE = 0.25

    def get_description(self) -> str:
        return f"{self._beverage.get_description()}, Caramelo"

    def cost(self) -> float:
        return self._beverage.cost() + self.BASE * self.get_size().factor
