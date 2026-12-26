
class Lekarstvo:
    def __init__(self, nazvanie, kolichestvo):
        self.nazvanie = nazvanie
        self.kolichestvo = kolichestvo

    def malo(self):
        return self.kolichestvo < 5

    def opisanie(self):
        return f' {self.nazvanie} : осталось {self.kolichestvo }'

    def privezli(self, skolko):
        self.kolichestvo += skolko


    def prodali(self, skolko):
        if skolko > self.kolichestvo:
            print('столько нет ')
        else:
            self.kolichestvo -= skolko

