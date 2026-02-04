from datetime import datetime


saldoatual = 0
extrato = []
categorias_deposito = [
  "Salário", "Investimentos", "Freelance", "Vendas",
  "Auxílios/Benefícios", "Reembolsos", "Presentes",
  "Aluguel/Imóveis", "Rendimentos", "Empréstimos",
  "Prêmios/Bônus", "Outros"
]
categorias_saque = [
  "Alimentação", "Moradia", "Transporte", "Saúde",
  "Educação", "Lazer", "Vestuário", "Contas Fixas",
  "Investimentos", "Compras", "Impostos", "Viagens",
  "Presentes", "Outros"
]


def depositar():
    global saldoatual
    global extrato
   
    print("═" * 40)
    valor = float(input("\nDigite o valor a depositar (no lugar de ',' usar '.'): "))


    if valor > 0:
        print("\nSelecione a categoria do depósito:")
        for i, categoria in enumerate(categorias_deposito):
            print(f"  {i+1} - {categoria}")
       
        while True:
            try:
                opcao_categoria = int(input("\n▸ Digite o número da categoria: "))
                if 1 <= opcao_categoria <= len(categorias_deposito):
                    categoria = categorias_deposito[opcao_categoria - 1]
                    break
                else:
                    print("═" * 40)
                    print("\n❌ Opção inválida. Digite um número entre 1 e", len(categorias_deposito))
                    print("═" * 40)
            except ValueError:
                print("═" * 40)
                print("\n❌ Opção inválida. Digite um número inteiro.")


        data = datetime.now().strftime("%d/%m/%Y %H:%M")
       
        saldoatual += valor
        extrato.append(
            {
                "tipo": "Depósito",
                "data": data,
                "valor": f"{valor:.2f}",
                "categoria": categoria
            }
        )
        print("═" * 40)
        print(f"\n✅ Depósito de R${valor:.2f} realizado com sucesso.")
    else:
        print("═" * 40)
        print("\n❌ Valor inválido, o valor do deposito deve ser maior que 0.")


def sacar():
    global saldoatual
    global extrato
   
    print("═" * 40)
    valor = float(input("\nDigite o valor a sacar (no lugar de ',' usar '.'): "))


    if valor > 0:
        if valor > saldoatual:
            print("\n❌ Saldo insuficiente.")
        else:
            print("\nSelecione a categoria do saque:")
            for i, categoria  in enumerate(categorias_saque):
                print(f"  {i+1} - {categoria}")


            while True:
                try:
                    opcao_categoria = int(input("\n▸ Digite o número da categoria: "))
                    if 1 <= opcao_categoria <= len(categorias_saque):
                        categoria = categorias_saque[opcao_categoria - 1]
                        break
                    else:
                        print("═" * 40)
                        print("\n❌ Opção inválida. Digite um número entre 1 e", len(categorias_saque))
                        print("═" * 40)
                except ValueError:
                    print("═" * 40)
                    print("\n❌ Opção inválida. Digite um número inteiro.")


            data = datetime.now().strftime("%d/%m/%Y %H:%M")


            saldoatual -= valor
            extrato.append(
                {
                    "tipo": "Saque",
                    "data": data,
                    "valor": f"{valor:.2f}",
                    "categoria": categoria
                }
            )
            print("═" * 40)
            print(f"\n✅ Saque de R${valor:.2f} realizado com sucesso.")
    else:
        print("═" * 40)
        print("\n❌ Valor inválido, o valor do saque deve ser maior que 0.")
   
def mostrar_extrato():
    print("═" * 40)
    print("\n📋 EXTRATO:")
    print("═" * 40)
    print()
 
    for movimento in extrato:
        print(f"{movimento['data']} - {movimento['tipo']} de R${movimento['valor']} - ({movimento['categoria']})")


def mostrar_gastos_por_categoria():
    print("═" * 40)
    print("\n📊 Gastos por Categoria:")
    print("═" * 40)
    print()
    gastos_por_categoria = {}
    for movimento in extrato:
        if movimento['tipo'] == 'Saque':
            categoria = movimento['categoria']
            valor = float(movimento['valor'])
            if categoria in gastos_por_categoria:
                gastos_por_categoria[categoria] += valor
            else:
                gastos_por_categoria[categoria] = valor


    for categoria, valor in gastos_por_categoria.items():
        print(f"  {categoria}: R${valor:.2f}")


print("\n💰 CONTROLE FINANCEIRO 💰")


while True:
    print("═" * 40)
    print(f"\n💵 Saldo atual: R${saldoatual:.2f}")
    print("═" * 40)
 
    print("\nOpções:")
    print("1 - 📥 Depositar")
    print("2 - 📤 Sacar")
    print("3 - 📋 Extrato")
    print("4 - 📊 Gastos por Categoria")
    print("5 - 🚪 Sair")
   
    try:
        opcao = int(input("\n▸ Digite o número da opção desejada: "))
       
        if opcao == 1:
            depositar()
        elif opcao == 2:
            sacar()
        elif opcao == 3:
            mostrar_extrato()
        elif opcao == 4:
            mostrar_gastos_por_categoria()
        elif opcao == 5:
            print("═" * 40)
            print("\n👋 Encerrando o programa...")
            break
        else:
            print("\n❌ Opção inválida. Tente novamente.\n")
    except ValueError:
        print("\n❌ Por favor, digite um número válido.\n")
