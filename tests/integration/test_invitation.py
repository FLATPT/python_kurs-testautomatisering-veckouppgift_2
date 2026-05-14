import pytest
from src.uppgift_1_invitation.invitation_service import InvitationService
from src.uppgift_1_invitation.response_service import ResponseService


"""Integrationstest: Gäst får inbjudan och bekräftar närvaro."""
@pytest.mark.integration
def test_send_invitation_and_confirm_attendance(mocker):
    invitation_service = InvitationService()
    name = "Anna"
    message = "Du är inbjuden till Sommarfesten! Vänligen, bekräfta om du kommer att delta."

    # Spy på send_invitation för att verifiera att den anropas korrekt
    spy = mocker.spy(invitation_service, 'send_invitation')

    response_service = ResponseService(invitation_service)


    # Skicka en inbjudan
    invitation = invitation_service.send_invitation(name, message)

    spy.assert_called_once_with(name, message)  # Verifiera att send_invitation anropas med rätt argument
    assert invitation is True  # send_invitation returnerar True


    # Bekräfta närvaro
    confirmation = response_service.confirm_attendance(name)

    assert response_service.confirmations[name] is True # namnet finns i confirmations och är markerat som True
    assert confirmation is True # confirm_attendance returnerar True
    assert spy.call_count == 1      # send_invitation anropas endast en gång