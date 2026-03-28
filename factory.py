from abc import ABC, abstractmethod
''' this is the business logic of payment design pattern example '''
class mode_of_payment(ABC):
    @abstractmethod
    def payment_process_transaction(self,amount):
        print(f'Processing payment of amount: {amount}')
class CreditCardPayment(mode_of_payment):
    def payment_process_transaction(self, amount):
        print('Payment processed using Credit Card.')
        super().payment_process_transaction(amount)
       
class PayPalPayment(mode_of_payment):
    def payment_process_transaction(self, amount):
        print('Payment processed using PayPal.')
        super().payment_process_transaction(amount)
        

''' this is the factory class to create payment objects '''
class payment_factory(ABC):
    @abstractmethod
    def create_payment_method(self)->mode_of_payment:
        pass
    def process_payment(self, amount):
        payment_method = self.create_payment_method()
        payment_method.payment_process_transaction(amount)
class credit_card_factory(payment_factory):
    def create_payment_method(self) -> mode_of_payment:
        return CreditCardPayment()
class paypal_factory(payment_factory):
    def create_payment_method(self) -> mode_of_payment:
        return PayPalPayment()

factory=credit_card_factory()
factory.process_payment(100)
factory=paypal_factory()
factory.process_payment(200)