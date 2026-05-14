class BankAccount:
    def __init__(self, owner,balance, logger):
        self.owner = owner
        self.balance = balance
        self.logger = logger

    def deposit(self, amount):
        self.balance += amount
        self.logger.log(f"deposit: {amount} kr, saldo {self.balance} kr")  # Loggar insättningen med det nya saldot


    def withdraw(self, amount):
        if self.balance >= amount:
            self.balance -= amount
            self.logger.log(f"withdraw: {amount} kr, saldo {self.balance} kr")  # Loggar uttaget med det nya saldot
            return True
        else:
            self.logger.log(f"withdraw: kunde inte ta ut {amount} kr från kontot")  # Loggar att uttaget inte kunde genomföras på grund av otillräckliga medel
            return False


