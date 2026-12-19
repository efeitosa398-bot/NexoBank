import textwrap
from abc import ABC, abstractmethod
from datetime import datetime


# =========================================
# NEXOBANK - SISTEMA BANCARIO
# =========================================


class Cliente:
    def __init__(self, endereco):
        self.endereco = endereco
        self.contas = []

    def realizar_transacao(self, conta, transacao):
        transacao.registrar(conta)

    def adicionar_conta(self, conta):
        self.contas.append(conta)


class PessoaFisica(Cliente):
    def __init__(self, nome, data_nascimento, cpf, endereco):
        super().__init__(endereco)
        self.nome = nome
        self.data_nascimento = data_nascimento
        self.cpf = cpf


class Conta:
    def __init__(self, numero, cliente):
        self._saldo = 0.0
        self._numero = numero
        self._agencia = "0001"
        self._cliente = cliente
        self._historico = Historico()

    @classmethod
    def nova_conta(cls, cliente, numero):
        return cls(numero, cliente)

    @property
    def saldo(self):
        return self._saldo

    @property
    def numero(self):
        return self._numero

    @property
    def agencia(self):
        return self._agencia

    @property
    def cliente(self):
        return self._cliente

    @property
    def historico(self):
        return self._historico

    def sacar(self, valor):
        if valor <= 0:
            print("\n[ERRO] Informe um valor válido.")
            return False

        if valor > self._saldo:
            print("\n[ERRO] Saldo insuficiente.")
            return False

        self._saldo -= valor
        print("\n[OK] Saque realizado com sucesso!")
        return True

    def depositar(self, valor):
        if valor <= 0:
            print("\n[ERRO] Informe um valor válido.")
            return False

        self._saldo += valor
        print("\n[OK] Depósito realizado com sucesso!")
        return True


class ContaCorrente(Conta):
    def __init__(self, numero, cliente, limite=500, limite_saques=3):
        super().__init__(numero, cliente)
        self._limite = limite
        self._limite_saques = limite_saques

    def sacar(self, valor):
        numero_saques = sum(
            transacao["tipo"] == "Saque"
            for transacao in self.historico.transacoes
        )

        if valor <= 0:
            print("\n[ERRO] Valor de saque inválido.")
            return False

        if numero_saques >= self._limite_saques:
            print("\n[ERRO] Limite de saques atingido.")
            return False

        if valor > self._limite:
            print("\n[ERRO] Valor acima do limite por saque.")
            return False

        return super().sacar(valor)

    def __str__(self):
        return (
            f"Agência: {self.agencia}\n"
            f"Conta: {self.numero}\n"
            f"Titular: {self.cliente.nome}\n"
            f"Saldo: R$ {self.saldo:.2f}"
        )


class Historico:
    def __init__(self):
        self._transacoes = []

    @property
    def transacoes(self):
        return self._transacoes

    def adicionar_transacao(self, transacao):
        self._transacoes.append({
            "tipo": transacao.__class__.__name__,
            "valor": transacao.valor,
            "data": datetime.now().strftime("%d/%m/%Y %H:%M:%S")
        })


class Transacao(ABC):
    @property
    @abstractmethod
    def valor(self):
        pass

    @abstractmethod
    def registrar(self, conta):
        pass


class Deposito(Transacao):
    def __init__(self, valor):
        self._valor = valor

    @property
    def valor(self):
        return self._valor

    def registrar(self, conta):
        sucesso = conta.depositar(self.valor)

        if sucesso:
            conta.historico.adicionar_transacao(self)


class Saque(Transacao):
    def __init__(self, valor):
        self._valor = valor

    @property
    def valor(self):
        return self._valor

    def registrar(self, conta):
        sucesso = conta.sacar(self.valor)

        if sucesso:
            conta.historico.adicionar_transacao(self)


# =========================================
# FUNCOES DO SISTEMA
# =========================================


def menu():
    texto = """
    ========================================
                  NEXOBANK
             SISTEMA BANCARIO
    ========================================

    [1] Depositar
    [2] Sacar
    [3] Consultar extrato
    [4] Criar conta
    [5] Listar contas
    [6] Cadastrar cliente
    [0] Sair

    ========================================
    Escolha uma opção: """

    return input(textwrap.dedent(texto))


def localizar_cliente(cpf, clientes):
    for cliente in clientes:
        if cliente.cpf == cpf:
            return cliente

    return None


def localizar_conta(cliente):
    if not cliente.contas:
        print("\n[ERRO] Cliente não possui conta.")
        return None

    print("\nContas disponíveis:")

    for conta in cliente.contas:
        print(f"Conta {conta.numero} - Saldo: R$ {conta.saldo:.2f}")

    while True:
        numero = input("Informe o número da conta: ").strip()

        for conta in cliente.contas:
            if str(conta.numero) == numero:
                return conta

        print("Conta não encontrada. Tente novamente.")


def ler_valor(mensagem):
    while True:
        try:
            valor = float(input(mensagem).replace(",", "."))

            if valor <= 0:
                print("Digite um valor maior que zero.")
                continue

            return valor

        except ValueError:
            print("Valor inválido.")


def depositar(clientes):
    cpf = input("CPF do cliente: ").strip()
    cliente = localizar_cliente(cpf, clientes)

    if cliente is None:
        print("\nCliente não encontrado.")
        return

    conta = localizar_conta(cliente)

    if conta is None:
        return

    valor = ler_valor("Valor do depósito: R$ ")
    cliente.realizar_transacao(conta, Deposito(valor))


def sacar(clientes):
    cpf = input("CPF do cliente: ").strip()
    cliente = localizar_cliente(cpf, clientes)

    if cliente is None:
        print("\nCliente não encontrado.")
        return

    conta = localizar_conta(cliente)

    if conta is None:
        return

    valor = ler_valor("Valor do saque: R$ ")
    cliente.realizar_transacao(conta, Saque(valor))


def exibir_extrato(clientes):
    cpf = input("CPF do cliente: ").strip()
    cliente = localizar_cliente(cpf, clientes)

    if cliente is None:
        print("\nCliente não encontrado.")
        return

    conta = localizar_conta(cliente)

    if conta is None:
        return

    print("\n========== EXTRATO NEXOBANK ==========")

    if not conta.historico.transacoes:
        print("Nenhuma movimentação realizada.")

    else:
        for transacao in conta.historico.transacoes:
            print(
                f'{transacao["data"]} | '
                f'{transacao["tipo"]} | '
                f'R$ {transacao["valor"]:.2f}'
            )

    print("--------------------------------------")
    print(f"Saldo atual: R$ {conta.saldo:.2f}")
    print("======================================")


def cadastrar_cliente(clientes):
    cpf = input("CPF: ").strip()

    if localizar_cliente(cpf, clientes):
        print("\nJá existe um cliente com esse CPF.")
        return

    nome = input("Nome completo: ").strip()
    data_nascimento = input("Data de nascimento: ").strip()
    endereco = input("Endereço: ").strip()

    if not nome or not data_nascimento or not endereco:
        print("\nPreencha todos os campos.")
        return

    cliente = PessoaFisica(
        nome=nome,
        data_nascimento=data_nascimento,
        cpf=cpf,
        endereco=endereco
    )

    clientes.append(cliente)

    print("\nCliente cadastrado com sucesso!")


def criar_conta(numero_conta, clientes, contas):
    cpf = input("CPF do cliente: ").strip()
    cliente = localizar_cliente(cpf, clientes)

    if cliente is None:
        print("\nCliente não encontrado.")
        return numero_conta

    conta = ContaCorrente.nova_conta(
        cliente=cliente,
        numero=numero_conta
    )

    contas.append(conta)
    cliente.adicionar_conta(conta)

    print("\nConta criada com sucesso!")
    print(conta)

    return numero_conta + 1


def listar_contas(contas):
    if not contas:
        print("\nNenhuma conta cadastrada.")
        return

    print("\n========== CONTAS NEXOBANK ==========")

    for conta in contas:
        print("-" * 35)
        print(conta)

    print("-" * 35)


# =========================================
# EXECUCAO PRINCIPAL
# =========================================


def main():
    clientes = []
    contas = []
    numero_conta = 1

    while True:
        opcao = menu().strip()

        if opcao == "1":
            depositar(clientes)

        elif opcao == "2":
            sacar(clientes)

        elif opcao == "3":
            exibir_extrato(clientes)

        elif opcao == "4":
            numero_conta = criar_conta(
                numero_conta,
                clientes,
                contas
            )

        elif opcao == "5":
            listar_contas(contas)

        elif opcao == "6":
            cadastrar_cliente(clientes)

        elif opcao == "0":
            print("\nObrigado por utilizar o NexoBank!")
            break

        else:
            print("\nOpção inválida. Tente novamente.")


if __name__ == "__main__":
    main()
