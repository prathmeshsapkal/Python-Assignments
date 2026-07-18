# 2. Write a Python program to implement a class named BankAccount.

class BankAccount:
    ROI = 10.5

    def __init__(self, Name, Amount):
        self.Name = Name
        self.Amount = Amount

    def Display(self):
        print("Account Holder :", self.Name)
        print("Current Balance :", self.Amount)

    def Deposit(self):
        Value = float(input("Enter amount to deposit : "))
        self.Amount = self.Amount + Value
        print("Amount deposited successfully.")

    def Withdraw(self):
        Value = float(input("Enter amount to withdraw : "))

        if Value <= self.Amount:
            self.Amount = self.Amount - Value
            print("Amount withdrawn successfully.")
        else:
            print("Insufficient balance.")

    def CalculateInterest(self):
        Interest = (self.Amount * BankAccount.ROI) / 100
        return Interest

def main():
    Size = int(input("Enter number of accounts : "))

    for i in range(Size):
        print("\nAccount", i + 1)

        Name = input("Enter account holder name : ")
        Amount = float(input("Enter initial amount : "))

        Obj = BankAccount(Name, Amount)

        Obj.Display()

        Obj.Deposit()
        Obj.Display()

        Obj.Withdraw()
        Obj.Display()

        print("Interest :", Obj.CalculateInterest())
        print()

if __name__ == "__main__":
    main()