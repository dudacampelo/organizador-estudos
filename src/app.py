import requests
import urllib3

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)
tarefas = []
def buscar_frase():
    resposta = requests.get(
    "https://api.quotable.io/random",
    verify=False
)
    if resposta.status_code == 200:
        dados = resposta.json()
        return dados["content"]

    return "Não foi possível carregar frase."

def adicionar_tarefa(nome, prioridade):
    tarefa = {"nome": nome, "prioridade": prioridade}
    tarefas.append(tarefa)
    return tarefa

def listar_tarefas():
    return tarefas

def remover_tarefa(indice):
    if 0 <= indice < len(tarefas):
        return tarefas.pop(indice)
    return None

def main():
    while True:
        print("\nOrganizador de Estudos")
        print("1 - Adicionar tarefa")
        print("2 - Listar tarefas")
        print("3 - Remover tarefa")
        print("4 - Ver frase motivacional")
        print("5 - Sair")

        opcao = input("Escolha: ")

        if opcao == "1":
            nome = input("Nome da tarefa: ")
            prioridade = input("Prioridade (Alta/Média/Baixa): ")
            adicionar_tarefa(nome, prioridade)

        elif opcao == "2":
            for i, t in enumerate(tarefas):
                print(f"{i} - {t['nome']} ({t['prioridade']})")

        elif opcao == "3":
            indice = int(input("Número da tarefa: "))
            remover_tarefa(indice)

        elif opcao == "4":
            frase = buscar_frase()
            print(f"\nFrase motivacional: {frase}")

        elif opcao == "5":
            break

if __name__ == "__main__":
    main()