import pytest

from src.uppgift_4_transaktioner.logger import Logger
from src.uppgift_4_transaktioner.bank_account import BankAccount

pytestmark = pytest.mark.integration

@pytest.fixture
def bank_account_setup(mocker):
    logger = Logger()  # Skapar en instans av Logger för att använda i testet
    spy_logger = mocker.spy(Logger,'log')  # Skapar en spion på logger.log-metoden för att kunna verifiera loggning i testet

    account_1 = BankAccount("Anna", 1000, logger)  # Skapar en instans av BankAccount med namnet "Anna", startbalans 1000 och logger som loggningsmekanism
    account_2 = BankAccount("Bertil", 500, logger)  # Skapar en instans av BankAccount med namnet "Bertil", startbalans 500 och logger som loggningsmekanism

    return account_1, account_2, spy_logger,logger


def test_deposit(bank_account_setup):
    account_1, _, spy_logger, logger = bank_account_setup
    account_1.deposit(200)

    assert account_1.balance == 1200
    spy_logger.assert_called_with(logger, "deposit: 200 kr, saldo 1200 kr") # Verifierar att loggningen sker korrekt

def test_withdraw_with_sufficient_balance(bank_account_setup):
    _, account_2, spy_logger, logger = bank_account_setup
    account_2.withdraw(300)

    assert account_2.balance == 200
    spy_logger.assert_called_with(logger, "withdraw: 300 kr, saldo 200 kr") # Verifierar att loggningen sker korrekt

def test_withdraw_with_insufficient_balance(bank_account_setup):
    account_1, _, spy_logger, logger = bank_account_setup
    account_1.withdraw(1500)

    assert account_1.balance == 1000  # Saldo ska inte ändras eftersom uttaget inte kan genomföras
    spy_logger.assert_called_with(logger, "withdraw: kunde inte ta ut 1500 kr från kontot") # Verifierar att loggningen sker korrekt när uttaget inte kan genomföras på grund av otillräckliga medel

# TODO: Lägg till fler integrationstester för Transaction-klassen, t.ex. test_transfer_with_sufficient_balance och test_transfer_with_insufficient_balance, där du testar överföringar mellan två bankkonton och verifierar både saldon och loggning.