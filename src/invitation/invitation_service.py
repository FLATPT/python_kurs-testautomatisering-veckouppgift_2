class InvitationService:
    def send_invitation(self, name, message):
        print(f"Invitation sent to {name}: {message}")
        return True