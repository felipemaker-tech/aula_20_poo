class conta:
    def_int_(self, TitularDigitado, saudoDigitado)
    self.titular = tilarDigitado
    self.saudo = saudoDigitado

    def depositar(self, valorDijitado):
        self.saldo += valorDigitado
    
    def sacar (self, valorDigitado):
        if valorDigitado > self.saldo:
            print("voce não pode sacar esse valor!")
        else:
            self.saldo -= valorDigitado

    def exibirSaldo(self):
        print(f"O valor em conta é {self.saldo}")

        conta = contaBancaria("luiz, 1000")
        conta.exibirSaldo()
        conta.depositar(5000)
        conta.exibirSaldo()
        conta.sacar(1000)
        conta.exibirSaldo()
    





