from src.member_service import MemberService


class Event:
    def __init__(self):
        self.members = []

    def get_members(self):
        return self.members

    # Registrerar en ny medlem i klubben, och skriver upp denna på arrangemanget
    def register_new_member(self, name, member_service):
        member_service.add_member(name)
        self.sign_up(name)  # registrerar medlem i eventet

    # Skriver upp en medlem på arrangemanget
    def sign_up(self, name):
        self.members.append(name)

'''Event - beskriver ett arrangemang, kan registrera nya medlemmar
Property: en lista med anmälda medlemmar
def register_new_member() ← integrationstest
Registrerar en ny medlem i klubben, och skriver upp denna på arrangemanget
def sign_up() ← enhetstest
Skriver upp en medlem på arrangemanget
'''