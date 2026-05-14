import pytest

from src.uppgift_2_anmalningar.member_service import MemberService

@pytest.mark.unit
def test_add_member(mocker):
    member_service = MemberService()
    spy = mocker.spy(member_service, 'add_member') # Skapar en spion på add_member-metoden i MemberService för att verifiera att den anropas korrekt

    member_service.add_member('Alice')  # Anropar add_member-metoden för att lägga till "Alice" som medlem

    spy.assert_called_once_with('Alice') # Verifierar att add_member-metoden anropades exakt en gång med argumentet "Alice"

    assert "Alice" in member_service.members # Kontrollerar att "Alice" faktiskt lades till i medlemslistan i MemberService




