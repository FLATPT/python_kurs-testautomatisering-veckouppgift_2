class Transaction:

    def transfer(self,amount, from_account, to_account):
        if from_account.balance >= amount:  # Kontrollera om det finns tillräckligt med pengar på från-kontot
            from_account.withdraw(amount)  # Ta ut pengar från från-kontot
            to_account.deposit(amount)     # Sätt in pengar på till-kontot
            return True
        else:
            from_account.logger.log(f"transfer: kunde inte överföra {amount} kr från {from_account} till {to_account} på grund av otillräckliga medel")  # Loggar att överföringen inte kunde genomföras på grund av otillräckliga medel
            return False