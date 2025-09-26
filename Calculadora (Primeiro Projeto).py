import math as mt

print ("\nOlá! Qual é o seu nome ?")
nome = input("\nNome:")
print ( "\nBem vindo(a)",nome)
def calculadora():
    historico = []
    while True:
        print("\n" + "="*30)
        print("=== CALCULADORA SIMPLES ===")
        print("="*30)
        print("Selecione a operação:")
        print("1. Adição (+)")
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
            escolha = input("Escolha a Operação:")

            if escolha == '9':
                print("\n" + "="*40)
                print("=== HISTÓRICO DE OPERAÇÕES ===")
                print("="*40)
                if not historico: 
                    print("Nenhuma operação realizada ainda!")
                else:
                    for x in historico:
                        print(x)
                continue

            if escolha == '10':
                historico.clear()
                print("\nHistórico limpo com sucesso!")
                continue


            if escolha == '8':
                print(f"Obrigado {nome} e até logo!")
                break

            if escolha == '6':
                num = float(input("Escolha um número:"))
                if num < 0:
                    print("Não existe raiz quadrada de número negativo!")
                    continue
                resultado = mt.sqrt(num)
                print(f"\n Raiz quadrada de {num} é = {resultado}!")

            elif escolha == '7':
                valor = float(input("Digite o valor: "))
                porcentagem = float(input("Digite a porcentagem: "))
                resultado = (valor*porcentagem)/100
                print(f"\n {porcentagem}% de {valor} = {resultado}")

            else:

                if escolha not in ["1","2","3","4","5","9"]:
                    print("Opção Inválida!")
                    continue
            

                num1 = float(input("\nDigite o primeiro número:"))
                num2 = float(input("\nDigite o segundo número:"))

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
                    if num2 <= 0:
                        print("Erro: Divisão por zero não é permitida!")
                        continue
                    resultado = num1 / num2
                    operacao = "/"
                elif escolha == '5':
                    resultado = num1 ** num2
                    operacao = "**"
         

                print (f"\n Resultado: {num1} {operacao} {num2} = {resultado}")
                historico.append(f"\n Resultado: {num1} {operacao} {num2} = {resultado:.4f}")
            

            continuar = input("\nDeseja fazer outra operação? (s/n): ").lower()
            if continuar != 's':
                print("Obrigado por usar a calculadora!")
                break
                
        except ValueError:
            print("Erro: Por favor, digite números válidos!")
        except Exception as e:
            print(f"Ocorreu um erro: {e}")

if __name__ == "__main__":
    calculadora()
    


