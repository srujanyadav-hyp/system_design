class Sandwich:
    def __init__(self):
        self.bread_type='Regular Bread'
        self.main_filling='Veggie'
        self.sauce='No Sauce'
        self.is_tosted=False
    def display(self):
        toast_status='Toasted' if self.is_tosted else 'Not Toasted'
        print(f'Sandwich with {self.bread_type}, {self.main_filling}, {self.sauce}, {toast_status}')
class SandwichBuilder:
    def __init__(self):
        self.sandwich=Sandwich()
    def set_bread_type(self, bread_type):
        self.sandwich.bread_type=bread_type
        return self
    def set_main_filling(self, main_filling):
        self.sandwich.main_filling=main_filling
        return self
    def set_sauce(self, sauce):
        self.sandwich.sauce=sauce
        return self
    def toast(self):
        self.sandwich.is_tosted=True
        return self
    def build(self):
        return self.sandwich


builder1 = SandwichBuilder()


my_sandwich1 = (builder1
                .set_bread("Wheat Bread")
                .add_filling("Chicken")
                .add_sauce("Mayo")
                .toast_it() 
                .build())

my_sandwich1.display()