class ContaBancaria:
    def __init__(self, titular: str) -> None:
        self.titular: str = titular
        self.saldo: float = 0

        print(f"Conta de {self.titular} aberta com sucesso!")

    def depositar(self, valor: float):
        if valor > 0:
            self.saldo += valor

            print(
                f"\nTitular:{self.titular}\n"
                f"Depósito de R$ {valor:.2f} realizado com Sucesso.\n"
                f"Novo Saldo: R$ {self.saldo:.2f}.\n",
            )

    def sacar(self, valor: float):
        if self.saldo >= valor:
            self.saldo -= valor

            print(
                f"\nTitular:{self.titular}\n"
                f"Depósito de R$ {valor:.2f} realizado com Sucesso.\n"
                f"Novo Saldo: R$ {self.saldo:.2f}.\n",
            )
        else:
            print(
                f"\nTitular:{self.titular}\n"
                f"Tentativa de saque de R$ {valor:.2f}.\n"
                f"Saldo: R$ {self.saldo:.2f}.\n"
                "Saldo Insuficiente",
            )


conta_joao = ContaBancaria(titular="João")
conta_maria = ContaBancaria(titular="Maria")

conta_joao.depositar(valor=1000)
conta_maria.depositar(valor=500)
