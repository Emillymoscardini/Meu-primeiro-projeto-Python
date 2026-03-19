print(' Bem vindos a lista de contatos da Emilly Barbosa Moscardini ')

lista_contatos = []
id_global = 123456

# Função de cadastro de contatos
def cadastrar_contato(id):
    print('\n---------------------------------------------------------------')
    print('--------------------MENU CADASTRAR CONTATO---------------------')
    print('---------------------------------------------------------------')   
    print(f'\nID da lista: {id}')
    nome = input('\nInforme o nome do contato: ')
    atividade = input('Informe a atividade do contato: ')
    telefone = int(input('Informe o telefone do contato: '))   

# Dicionário que contém as informações de cadastro dos contatos
    dic_contato = {'id': id, 'nome': nome, 'atividade': atividade, 'telefone': telefone}

    lista_contatos.append(dic_contato.copy())

# Função responsável por consultar contatos
def consultar_contato(): 
    while True:
        print('\n---------------------------------------------------------------')
        print('--------------------MENU CONSULTAR CONTATO---------------------')
        print('---------------------------------------------------------------')
        print('\nEscolha a opção desejada: ')
        print('\n 1 - Consultar Todos \n 2 - Consultar por ID \n 3 - Consultar por atividade \n 4 - Retornar ao menu ')
        
        opc = input('\n>>>')
        
        # Condicionais que passam por todas as opções de escolha que o usuário pode ter
        if opc == '1':
            print("\nTodos os contatos:")
            for contato in lista_contatos:
                print(contato)

        elif opc == '2':
            id = int(input('informe o ID: '))
            for contato in lista_contatos:
                if contato['id'] == id:
                    for chave in contato:
                        print(f"{chave}: {contato[chave]}")
                    print()
        elif opc == '3':
            atividade = input('Informe a atividade: ')
            for contato in lista_contatos:
                if contato['atividade'] == atividade:
                    for chave in contato:
                        print(f'{chave}: {contato[chave]}')
                    print()
        elif opc == '4':
            return
        else:    
            print('Opção inválida. Tente novamente!')
            continue

# Função para remover contatos 
def remover_contato():
    while True:
        try:
            id_remover = int(input('Informe o ID do contato que deseja remover: '))
            for contato in lista_contatos:
                if contato['id'] == id_remover:
                    lista_contatos.remove(contato)
                    print(f"Contato com ID {id_remover} removido com sucesso!")
                    return
            print(f'ID inválido!.')
        except ValueError:
            print('ID inválido! O número precisa ser inteiro.')
            continue

# Menu do código principal que da início as escolhas do usuario
while True:
    print('\n---------------------------------------------------------------')
    print('-------------------------MENU PRINCIPAL------------------------')
    print('---------------------------------------------------------------')
    print('\nEscolha a opção desejada:')
    print('\n1 - Cadastrar contato')
    print('2 - Consultar contato(s)')
    print('3 - Remover contato')
    print('4 - Sair')

    # Solicita qual ação o usuário deseja que o código faça
    opc = int(input('>>> '))

    if opc == 1:
        id_global +=1
        cadastrar_contato(id_global)
    elif opc == 2:
        consultar_contato()
    elif opc == 3:
        remover_contato()    
    elif opc == 4: 
        break
    else:
        print('Opção errada! Tente novamente.')        
