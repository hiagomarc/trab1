import database
import ativos

def menu():
    database.inicializar_banco()
    while True:
        print("\n===== GESTÃO DE ATIVOS & VULNERABILIDADES =====")
        print("1. Cadastrar Ativo\n2. Consultar Ativos\n3. Gerenciar Ativo\n4. Remover Ativo\n0. Sair")
        opcao = input("\nSelecione: ").strip()

        if opcao == "1": ativos.cadastrar_ativo()
        elif opcao == "2": ativos.consultar_ativo()
        elif opcao == "3": ativos.gerenciar_ativo()
        elif opcao == "4": ativos.remover_ativo()
        elif opcao == "0": break
        else: print("[!] Opção inválida.")

if __name__ == "__main__":
    menu()