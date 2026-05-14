

class MemberService:
    def __init__(self):
        self.members = []

    def add_member(self, name): # Registrerar en ny medlem i klubben
        self.members.append(name)

'''MemberService - hanterar medlemskap till en förening
Property: en lista med alla medlemmar
 def add_member() ← enhetstest, spionera på denna
 Registrerar en ny medlem i klubben'''