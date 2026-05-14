from enum import member

import pytest
from pytest_mock import mocker

from src.member_service import MemberService
from src.event import Event

@pytest.fixture
def event(): # Skapar en fixture som returnerar en instans av Event, så att den kan användas i flera testfall
    return Event()

@pytest.mark.integration
def test_register_new_member(event):
    #Registrerar en ny medlem i klubben
    member_service = MemberService()    # Skapar en instans av MemberService för att använda i testet, ingen Mockning behövs eftersom vi testar integrationen mellan Event och MemberService
    name = "Zorba"

    event.register_new_member(name, member_service) # Registrerar en ny medlem i klubben, och skriver upp denna på arrangemanget

    # Testa Event-delen
    assert name in event.get_members()
    # Testa MemberService-delen
    assert name in member_service.members


