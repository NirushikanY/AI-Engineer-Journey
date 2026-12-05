class CreditCard:
    def pay(self):
        print("Paying with credit card.")

class Cash:
    def pay(self):
        print("Paying with cash.")

class BankTransfer:
    def pay(self):
        print("Paying with Bank Transfer")

def process_payment(payment_method):
    payment_method.pay()

process_payment(CreditCard())  # Output: Paying with credit card.
process_payment(Cash())        # Output: Paying with cash.      
process_payment(BankTransfer())  # Output: Paying with Bank Transfer    