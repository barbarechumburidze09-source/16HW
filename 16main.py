class BankAccount:

    bank_name = "TBC Bank"
    __total_accounts = 0  

    def __init__(self, owner, balance):
        BankAccount.__total_accounts += 1
        
        
        self.__account_number = f"AN{BankAccount.__total_accounts:04d}"
        
        self._owner = owner  
        
        if BankAccount.validate_amount(balance):
            self.__balance = balance  
        else:
            self.__balance = 0
            print("შეცდომა: საწყისი ბალანსი უარყოფითი ვერ იქნება! დაყენდა 0.")

    
    def deposit(self, amount):
        if self.validate_amount(amount):
            self.__balance += amount
            print(f"ანგარიშზე წარმატებით დაემატა: {amount} ლარი.")
        else:
            print("შეცდომა: შესატანი თანხა უნდა იყოს დადებითი!")

    def withdraw(self, amount):
        if self.validate_amount(amount):
            if self.__balance >= amount:
                self.__balance -= amount
                print(f"ანგარიშიდან წარმატებით გამოტანილია: {amount} ლარი.")
            else:
                print("შეცდომა: ანგარიშზე არ არის საკმარისი თანხა!")
        else:
            print("შეცდომა: გამოსატანი თანხა უნდა იყოს დადებითი!")

    def check_balance(self):
        return self.__balance

    def get_account_number(self):
        return self.__account_number

    def change_owner(self, new_owner):
        self._owner = new_owner

   
    @classmethod
    def get_total_accounts(cls):
        return cls.__total_accounts

    
    @staticmethod
    def validate_amount(amount):
        return amount > 0

    
    def __str__(self):
        return f"Account: {self.__account_number} | Owner: {self._owner}"