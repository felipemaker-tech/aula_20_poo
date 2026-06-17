class Aluno:
    def __init__(self, nome, nota):
        self.nome = nome
        self.nota = nota

    def mostrar_nota(self):
        print(f"Aluno: {self.nome}")
        print(f"Nota: {self.nota}")

    def verificar_aprovacao(self):
        if self.nota > 7:
            print("Aluno aprovado!")
        else:
            print("Aluno reprovado!")
