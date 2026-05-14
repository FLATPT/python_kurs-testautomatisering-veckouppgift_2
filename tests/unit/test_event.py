import pytest

from src.uppgift_2_anmalningar.event import Event


@pytest.fixture
def event(): # Skapar en fixture som returnerar en instans av Event, så att den kan användas i flera testfall
    return Event()

@pytest.mark.unit
def test_sign_up(event):
    name = "Johannes"
    event.sign_up(name) # Skriver upp en medlem på arrangemanget

    members = event.get_members()  # Kontrollerar att namnet är registrerad som deltagare i eventet
    assert name in members # Kontrollerar att "Johannes" är registrerad som deltagare i eventet
    assert len(members) == 1 # Kontrollerar att det bara finns en deltagare i eventet
