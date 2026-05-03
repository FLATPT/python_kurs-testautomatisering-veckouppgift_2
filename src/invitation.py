class InvitationService:
    def send_invitation(self, name, message):
        print(f"Invitation sent to {name}: {message}")
        return True

class ResponseService:
    def __init__(self, invitation_service):
        self.invitation_service = InvitationService()
        self.confirmations = {}     # Skapa en dictionary för att lagra bekräftelser

    def confirm_attendance(self, name):
        self.confirmations[name] = True  # Markera att personen har bekräftat sin närvaro
        print(f"{name} has confirmed attendance.")
        return True