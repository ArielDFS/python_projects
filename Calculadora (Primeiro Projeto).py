import math as mt

print("\nOlá! Qual é o seu nome?")
nome = input("Nome: ")
print("\nBem vindo(a)", nome)

def calculadora():
    historico = []
    
    while True:
        #Menu
        print("\n" + "="*27)
        print("=== CALCULADORA SIMPLES ===")
        print("="*27)
        print("Selecione a operação:")
        print("\n1. Adição (+)")
        print("2. Subtração (-)")
        print("3. Multiplicação (*)")
        print("4. Divisão (/)")
        print("5. Potência (**)")
        print("6. Raiz Quadrada (√)")
        print("7. Porcentagem (%)")
        print("8. Sair")
        print("9. Ver histórico")
        print("10. Limpar histórico")

        try:
            escolha = input("\nEscolha a Operação: ").strip()

            # Ver histórico
            if escolha == '9':
                print("\n" + "="*30)
                print("=== HISTÓRICO DE OPERAÇÕES ===")
                print("="*30)
                if not historico:
                    print("Nenhuma operação realizada ainda!")
                else:
                    for i, operacao in enumerate(historico, 1):
                        print(f"{i}. {operacao}")
                continue

            # Limpar histórico
            if escolha == '10':
                historico.clear()
                print("\nHistórico limpo com sucesso!")
                continue

            # Sair
            if escolha == '8':
                print(f"Obrigado {nome} e até logo!")
                break

            # Operações
            resultado = None
            operacao_str = ""
            
            if escolha == '6':
                num = float(input("Digite um número: "))
                if num < 0:
                    print("Não existe raiz quadrada de número negativo!")
                    continue
                resultado = mt.sqrt(num)
                operacao_str = f"√{num} = {resultado:.4f}"
                print(f"\nRaiz quadrada de {num} = {resultado:.4f}")

            elif escolha == '7':
                valor = float(input("Digite o valor: "))
                porcentagem = float(input("Digite a porcentagem: "))
                resultado = (valor * porcentagem) / 100
                operacao_str = f"{porcentagem}% de {valor} = {resultado:.4f}"
                print(f"\n{porcentagem}% de {valor} = {resultado:.4f}")

            elif escolha in ['1', '2', '3', '4', '5']:
                num1 = float(input("Digite o primeiro número: "))
                num2 = float(input("Digite o segundo número: "))

                if escolha == '1':
                    resultado = num1 + num2
                    operacao = "+"
                elif escolha == '2':
                    resultado = num1 - num2
                    operacao = "-"
                elif escolha == '3':
                    resultado = num1 * num2
                    operacao = "*"
                elif escolha == '4':
                    if num2 == 0:  
                        print("Erro: Divisão por zero não é permitida!")
                        continue
                    resultado = num1 / num2
                    operacao = "/"
                elif escolha == '5':
                    resultado = num1 ** num2
                    operacao = "**"
                
                operacao_str = f"{num1} {operacao} {num2} = {resultado:.2f}"
                print(f"\nResultado: {operacao_str}")

            else:
                print("Opção Inválida!")
                continue

            # Adicionar ao histórico apenas se uma operação foi realizada
            if operacao_str:
                historico.append(operacao_str)

            # Continuar ou sair
            continuar = input("\nDeseja fazer outra operação? (s/n): ").lower().strip()
            if continuar != 's':
                print(f"Obrigado por usar a calculadora, {nome}!")
                break

        except ValueError:
            print("Erro: Por favor, digite números válidos!")
        except Exception as e:
            print(f"Ocorreu um erro: {e}")

if __name__ == "__main__":
    calculadora()
