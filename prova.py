import os
resultado = ""
locacao = os.path.join(os.path.dirname(os.path.abspath(__file__)), "locacoes.txt")
def carregar():
    try:
        with open("locacoes.txt", "r") as arquivo:
            for linha in arquivo:
                categoria, dias = linha.strip().split(",")
                locacao = {
                    "categoria": categoria,
                    "dias": int(dias),
                }
                listar_locacoes.append(locacao)
    except FileNotFoundError:
        return []  
        print(f"Erro ao carregar o arquivo: {e}")
def salvar(carros):
        try:
            with open(locacao, "w", encoding="utf-8") as arquivo:
                arquivo.write(resultado + "\n")
                for locacao in carros:
                    arquivo.write(f"{locacao['categoria']},{locacao['dias']}\n")
#----------------------------------Questão 2-----------------------------------------------------------------  
def cadastrar_carro(carros):
     carros = []
     while True:
        print("===== CADASTRO DE LOCAÇÃO =====")
        print("Categoria do veículo: ")
        print("1. Econômico")
        print("2. Intermediário")
        print("3. SUV")
        print("4. Luxo")
        escolha = input("Escolha: ")
        if escolha == "1":
            categoria = "Econômico"
            break
        elif escolha == "2":
            categoria = "Intermediário"
            break
        elif escolha == "3":
            categoria = "SUV"
            break
        elif escolha == "4":
            categoria = "Luxo"
            break
        else:
            print("Opção inválida.")
            break
    
    dias = int(input("Digite a quantidade de dias de locação: "))
    if dias <= 0:
        print("A quantidade de dias deve ser maior que zero.")
        print(f"Locação cadastrada: Categoria: {categoria}, Dias: {dias}")
#--------------------------------Questão 3-----------------------------------------------------------------
def listar_locacoes(carros):
    if not carros:
        print("Nenhuma locação cadastrada.")
    else:
        for carro in carros:
            print(f"Locação{carro['id']} - Dias: {carro['dias']} - Categoria: {carro['categoria']:.2f}:")  
#------------------------------Questão 4---------------------------------------------------------------------
def consultar_estatisticas(carros):
    total_locacoes = len(carros)
    registro_categoria= sum(carros)
    quantidade_dias = registro_categoria / total_locacoes
    print(f"Total de locações: {total_locacoes}")
    print(f"Quantidade de registros de cada categoria: {registro_categoria}")
    print(f"Média de dias por locação: {quantidade_dias:.2f}")
    if not carros:
        print("Nenhuma locação cadastrada.")
#------------------------------Questão 1---------------------------------------------------------------------
def main():
    carros = carregar()
    while True:
        print("===== SISTEMA DE LOCAÇÕES DA LOCADORA =====")
        print("1. Cadastrar Locação")
        print("2. Listar Locações")
        print("3. Consultar estatísticas")
        print("4. Sair")
        opcao = input("Escolha uma opção: ")
        if opcao == "1":
            cadastrar_carro(carros)
        elif opcao == "2":
            listar_locacoes(carros)
        elif opcao == "3":
            consultar_estatisticas(carros)
        elif opcao == "4":
            break
        else:
            print("Opção inválida.")
if __name__ == "__main__":
    main()
