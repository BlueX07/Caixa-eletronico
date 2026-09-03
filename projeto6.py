def caixa_eletronico():
    saldo = 1500
    opcao = -1

    while opcao != 0:
        print("1 - Consultar saldo")
        print("2 - Sacar")
        print("3 - Depositar")
        print("0 - Sair")

        opcao = int(input("Escolha uma opção: "))

        if opcao == 1:
            print("Saldo: R$", saldo)
        
        elif opcao == 2:
            valor = float(input("Digite o valor do saque: "))
            if valor > 0 and valor <= saldo:
                saldo -= valor
                print("Saque realizado.")
                print("Saldo atual: R$", saldo)
            elif valor <= 0:
                print("O valor tem que ser positivo.")
            else:
                print("Saldo insuficiente.")
        
        elif opcao == 3:
            valor = float(input("Digite o valor do depósito: "))
            if valor > 0:
                saldo += valor
                print("Depósito realizado.")
            else:
                print("Opção inválida.")

        elif opcao != 0:
            print("Opção inválida.")
    print("Sistema encerrado.")

caixa_eletronico()
