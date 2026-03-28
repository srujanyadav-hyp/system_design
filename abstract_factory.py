from abc import ABC, abstractmethod
class chair(ABC):
    @abstractmethod
    def sit_on(self):
        pass
class table(ABC):
    @abstractmethod
    def dine_on(self):
        pass
class VictorianChair(chair):
    def sit_on(self):
        print("Sitting on a Victorian Chair")
class ModernChair(chair):
    def sit_on(self):
        print("Sitting on a Modern Chair")
class VictorianTable(table):
    def dine_on(self):
        print("Dining on a Victorian Table")
class ModernTable(table):
    def dine_on(self):
        print("Dining on a Modern Table")
class furniture_factory(ABC):
    @abstractmethod
    def create_chair(self) -> chair:
        pass
    @abstractmethod
    def create_table(self) -> table:
        pass
class victorian_furniture_factory(furniture_factory):
    def create_chair(self) -> chair:
        return VictorianChair()
    def create_table(self) -> table:
        return VictorianTable()
class modern_furniture_factory(furniture_factory):
    def create_chair(self) -> chair:
        return ModernChair()
    def create_table(self) -> table:
        return ModernTable()
