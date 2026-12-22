class Bank:
    def __init__(self,accno,name,type,balance):
        self.accno=accno
        self.name=name
        self.type=type
        self.balance=balance

    def deposit(self,amount):
        self.balance+=amount
        print("Balance after deposit:",self.balance)

    def withdraw(self,amount):
        if amount<=self.balance:
            self.balance-=amount
            print("Balance after withdrawal:",self.balance)
        else:
            print("Insufficient balance")

    def display(self):
        print("Account Number:",self.accno)
        print("Name:",self.name)
        print("Account Type:",self.type)
        print("Balance:",self.balance)

b=Bank(101,"mukhthar","Savings",5000)
while True:
    print("\n1. Deposit Money")
    print("2. Withdraw Money")
    print("3. Display Account Details")
    print("4. Exit")
    ch=int(input("Enter your choice: "))
    if ch==1:
        amount=int(input("Enter deposit amount: "))
        b.deposit(amount)
    elif ch==2:
        amount=int(input("Enter withdraw amount: "))
        b.withdraw(amount)
    elif ch==3:
        b.display()
    elif ch==4:
        print("Thank You!")
        break
    else:
        print("Invalid choice")
