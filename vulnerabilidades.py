from constantes import SEVERIDADE, STATUS_VULN

def coletar_dados_vulnerabilidade():
    print("\n[Dica: Digite 'v' para voltar]")
    desc = input("Descrição da vulnerabilidade: ").strip()
    if desc.lower() == "v": return None

    while True:
        print("\nNíveis de Severidade:")
        for codigo, nome in SEVERIDADE.items():
            print(f"{codigo} - {nome}")
        s_input = input("Escolha o código da severidade: ").strip()
        if s_input.lower() == "v": return None
        if s_input.isdigit() and int(s_input) in SEVERIDADE:
            severidade_nome = SEVERIDADE[int(s_input)]
            break
        print("[!] Código inválido.")

    while True:
        print("\nStatus da Vulnerabilidade:")
        for codigo, nome in STATUS_VULN.items():
            print(f"{codigo} - {nome}")
        st_input = input("Escolha o código do status: ").strip()
        if st_input.lower() == "v": return None
        if st_input.isdigit() and int(st_input) in STATUS_VULN:
            st_cod = int(st_input)
            status_nome = STATUS_VULN[st_cod]
            break
        print("[!] Código inválido.")

    responsavel_corr = None
    if st_cod in [2, 3]:
        responsavel_corr = input("Nome do responsável pela ação/correção: ").strip()
        if responsavel_corr.lower() == "v": return None

    return { "descricao": desc, 
        "severidade": severidade_nome, 
        "status": status_nome, 
        "responsavel_correcao": responsavel_corr}