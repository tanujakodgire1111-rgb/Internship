# # #Problem statement
# # Your program must:
# # 1. Accept the account holder's name.
# # 2. Accept the initial account balance.
# # 3. Create a BankAccount object.
# # 4. Create a method deposit(amount) to add money.
# # 5. Create a method withdraw(amount) to withdraw money.
# # 6. Do not allow withdrawals if the amount exceeds the available balance.
# # 7. Do not allow deposits or withdrawals of zero or negative amounts.
# # 8. Create a method display() to show the account holder's name and current balance.
# # Special condition
# # Create two different bank account objects. Depositing or withdrawing money from one account must not affect the other account.
class bankaccount:
    def __init__(self):

        
        self.name = input("enter account holder names: ")
        self.balance = float(input("enter balance: "))

    def deposit(self):
        addamt = int(input("enter amt to add money: "))

        if addamt > 0:
            self.balance = self.balance + addamt
            print("amt added successsfully!, avl balance is: ", self.balance)
        else:
            print("amt should be positive")
    
    def withdraw(self):
        withdrawamt = int(input("entered amt for withdraw: "))
        if withdrawamt > 0:
            if withdrawamt <= self.balance:
                self.balance = self.balance - withdrawamt
                print("amt withdrawed successfully! , avl balnace is: ", self.balance)
            else:
                print("avl balance is not sufficient for withdraw! ")
        else:
            print("amt should be positive")
    def display(self):
        print("name is: ", self.name)
        print("balance is: ",self.balance)
s1 = bankaccount()
s2 = bankaccount()
s1.deposit()
s1.withdraw()
s2.deposit()
s2.withdraw()


