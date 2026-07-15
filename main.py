import datetime


pecas = [
    {
        "id":1,
        "nome":"Motor de Partida",
        "marca":"borsh",
        "valor":350,
        "quantidade":10,
        "ponto_reposicao":3,
        "status":"disponivel"
    }
]

servicos = [
    {
        "id":1,
        "nome":"Reparo Eletrico",
        "valor_hora":60.00,
        "status":"ativo"
    }
]

clientes = [
    {
        "id":1,
        "nome":"Bleidson",
        "telefone":"8999999999"    }
]

veiculos = [
    {
        "id":1,
        "cliente_id":1,
        "marca":"BMW",
        "modelo":"320i",
        "placa":"ABC2222"
    }
]

ordem_servico = [
    {
        "id":1,
        "cliente_id":1,
        "veiculo_id":1,
        "diagnostico":"Motor de Partida travado",
        "pecas":[],
        "servicos":[],
        "status":"em_analise",
        "data_abertura":"",
        "data_conclusao":None,
        "valor_total":0.0
    }
]


'''Validacao'''

def ler_int(mensagem):
    while True:
        try:
            valor = int(input(mensagem))
            if valor < 0:
                print("Digite um numero valido!")
                continue
            return valor
        except:
            print("Digite apenas numbers! ")


def ler_float(mensagem):
    while True:
        try:
            valor = float(input(mensagem))
            if valor < 0:
                print("Erro, Digite um numero valido!")
                continue
            return valor
        except:
            print("Erro, Digite apenas numeros! ")


def ler_string(mensagem):
    while True:
        try:
            valor = input(mensagem)
            if valor == "":
                print("Erro, Texto Vazio nao permitido!")
                continue
            return valor
        except:
            print("Erro, digite novamente!")

'''auxiliares'''
def gerar_id(lista):
    if not lista:
        return 1
    else:
        maior = 0 
        for i in lista:
            if i["id"] > maior:
                maior = i["id"]
        return maior + 1

def buscar_por_id(lista, id_procurado):
    for item in lista:
        if item["id"] == id_procurado:
            return item

    return None

'''Menu pecas'''
def verificar_peca(peca):
    if peca["status"] == "descontinuada":
        return
    elif peca["quantidade"] == 0:
        peca["status"] = "esgotada"
    elif peca["quantidade"] <= peca["ponto_reposicao"]:
        peca["status"] = "reposicao"
    else:
        peca["status"] = "disponivel"

def cadastrar_peca():
    novo_id = gerar_id(pecas)

    novo_nome = ler_string("Qual nome da peça? ")
    nova_marca = ler_string("Qual a marca da peça? ")
    novo_valor = ler_float("Qual valor? ")
    novo_quantidade = ler_int("Quantas adicionar ao estoque? ")
    novo_ponto_rep = ler_int("Qual ponto de reposicao? ")

    nova_peca = {
        "id":novo_id,
        "nome":novo_nome,
        "marca":nova_marca,
        "valor":novo_valor,
        "quantidade":novo_quantidade,
        "ponto_reposicao":novo_ponto_rep,
        "status":""
    }

    verificar_peca(nova_peca)

    pecas.append(nova_peca)
    print("Peça cadastrada com sucesso!")

def listar_pecas():
    if not pecas:
        print("Nenhuma Peça Cadastrada! ")
    else:
        print("="*30)
        print("Lista de Peças:")

        for i in pecas:
            print("-"*30)

            print(f"Id: {i['id']}\nNome: {i['nome']}\nMarca: {i['marca']}\nValor: R${i['valor']:.2f}\nQuantidade: {i['quantidade']} unidades\nPonto de Reposicao: {i['ponto_reposicao']}\nStatus: {i['status']}")

def atualizar_peca():
    listar_pecas()
    id_peca = ler_int("Qual id da peça que voce deseja editar? ")
    for i in pecas:
        if i['id'] == id_peca:
            print("Peca encontrada, Digite os novos dados!")

            novo_nome = ler_string("Qual nome da peça? ")
            nova_marca = ler_string("Qual a marca da peça? ")
            novo_valor = ler_float("Qual valor? ")
            novo_quantidade = ler_int("Quantas adicionar ao estoque? ")
            novo_ponto_rep = ler_int("Qual ponto de reposicao? ")

            i["nome"] = novo_nome
            i["marca"] = nova_marca
            i["valor"] = novo_valor
            i["quantidade"] = novo_quantidade
            i["ponto_reposicao"] = novo_ponto_rep

            verificar_peca(i)
            print("Peca atualizada!")
            return
    print("Peca Nao encontrada! ")
        
def deletar_peca():
    listar_pecas()
    id_peca = ler_int("Qual id da peça que voce deseja deletar? ")   
    for i in pecas:
        if i["id"] == id_peca:
            pecas.remove(i)
    print("Peça deletada com sucesso!")       

def registrar_entrada():
    listar_pecas()
    id_peca = ler_int("Qual id da peça que voce deseja icrementar? ")  
    quant_adquirida = ler_int("Quantas pecas foram adiquiridas? ") 
    for i in pecas:
        if i["id"] == id_peca:
            if i["status"] == "descontinuada":
                print("Não é possível registrar entrada em uma peça descontinuada!")
                return
            
            i["quantidade"] += quant_adquirida
            print(f"total de {i['quantidade']} pecas agora! ")
            verificar_peca(i)
            return
        
    print("Peça nao encontrada!")

def descontinuar_peca():
    id_peca = ler_int("Qual id da peça que voce deseja icrementar? ") 
    for i in pecas:
        if i["id"] == id_peca:
            i["status"] = "descontinuada"
            print("Peca descontinuada com sucesso! ")
            return
    print("Peça nao encontrada!")              

def menu_pecas():
        while True:
            print("="*30)
            print("Gerenciamento de Pecas")
            print("="*30)

            opt_pecas = ler_int("1 - Cadastrar peça" 
            "\n2 - Listar peças" 
            "\n3 - Atualizar peça" 
            "\n4 - Excluir peça" 
            "\n5 - Registrar entrada no estoque" 
            "\n6 - Descontinuar peça" 
            "\n0 - Voltar"
            "\nEscolha uma opção: "
            )


            if opt_pecas == 1:
                cadastrar_peca()

            elif opt_pecas == 2:
                listar_pecas()

            elif opt_pecas == 3:
                atualizar_peca()

            elif opt_pecas == 4:
                deletar_peca()

            elif opt_pecas == 5:
                registrar_entrada()

            elif opt_pecas == 6:
                descontinuar_peca()

            elif opt_pecas == 0:
                break


'''Servicos'''

def cadastrar_servico():
    novo_id = gerar_id(servicos)
    novo_nome = ler_string("Qual o nome do serviço? ")
    novo_valor_hora = ler_float("Qual o valor da hora de trabalho? ")

    novo_servico = {
        "id": novo_id,
        "nome": novo_nome,
        "valor_hora": novo_valor_hora,
        "status": "ativo"
    }
    servicos.append(novo_servico)
    print("Serviço cadastrado com sucesso!")
            

def listar_servicos():
    if not servicos:
        print("Nenhum serviço cadastrado!")
        return

    print("=" * 40)
    print("Lista De Servicos")
    print("=" * 30)

    for servico in servicos:
        print("-" * 30)
        print(f"ID: {servico['id']}")
        print(f"nome: {servico['nome']}")
        print(f"Valor por hora: R$ {servico['valor_hora']:.2f}")
        print(f"status: {servico['status']}")



def atualizar_servico():
    listar_servicos()

    if not servicos:
        return
    id_servico = ler_int("Qual o ID do serviço que deseja atualizar? ")
    servico = buscar_por_id(servicos, id_servico)

    if servico is None:
        print("Serviço não encontrado!")
        return

    servico["nome"] = ler_string("Digite o novo nome do serviço: ")
    servico["valor_hora"] = ler_float("Digite o novo valor por hora: ")
    print("Serviço atualizado com sucesso!")

def alterar_status_servico():

    listar_servicos()
    if not servicos:
        return

    id_servico = ler_int("Qual o ID do serviço? ")
    servico = buscar_por_id(servicos, id_servico)
    if servico is None:
        print("Serviço não encontrado!")
        return

    if servico["status"] == "ativo":
        servico["status"] = "inativo"
    else:
        servico["status"] = "ativo"

    print(f"Novo status do serviço: {servico['status']}")


def deletar_servico():
    listar_servicos()

    if not servicos:
        return
    id_servico = ler_int("Qual o ID do serviço que deseja deletar? ")
    servico = buscar_por_id(servicos, id_servico)
    if servico is None:
        print("Serviço não encontrado!")
        return
    servicos.remove(servico)
    print("Serviço deletado com sucesso!")

'''menu servicos'''

def menu_services():
    while True:
        print("=" * 30)
        print("Gerenciamento de servicos")
        print("=" * 30)

        opt_servico = ler_int(
            "\n1 - Cadastrar serviço"
            "\n2 - Listar serviços"
            "\n3 - Atualizar serviço"
            "\n4 - Ativar ou inativar serviço"
            "\n5 - Excluir serviço"
            "\n0 - Voltar"
            "\nEscolha uma opção: "
        )

        if opt_servico == 1:
            cadastrar_servico()

        elif opt_servico == 2:
            listar_servicos()

        elif opt_servico == 3:
            atualizar_servico()

        elif opt_servico == 4:
            alterar_status_servico()

        elif opt_servico == 5:
            deletar_servico()

        elif opt_servico == 0:
            break

        else:
            print("Opcao invalida!")

'''clientes'''
def cadastrar_cliente():

    novo_id = gerar_id(clientes)
    novo_nome = ler_string("Qual o nome do cliente? ")
    novo_telefone = ler_string("Qual o telefone do cliente? ")

    novo_cliente = {
        "id": novo_id,
        "nome": novo_nome,
        "telefone": novo_telefone
    }

    clientes.append(novo_cliente)
    print("Cliente cadastrado com sucesso!")


def listar_clientes():
    if not clientes:
        print("Sem cliente cadastrado!")
        return

    print("=" * 30)
    print("Lista De Clientes")
    print("=" * 30)

    for cliente in clientes:
        print("-" * 30)
        print(f"Id: {cliente['id']}")
        print(f"nome: {cliente['nome']}")
        print(f"telefone: {cliente['telefone']}")

def consultar_cliente():

    listar_clientes()
    if not clientes:
        return
    id_cliente = ler_int("Digite o Id do cliente: ")
    cliente = buscar_por_id(clientes, id_cliente)
    if cliente is None:
        print("Cliente não encontrado!")
        return

    print("=" * 30)
    print(f"Nome: {cliente['nome']}")
    print(f"Telefone: {cliente['telefone']}")
    print("Veículos vinculados:")

    encontrou_veiculo = False

    for veiculo in veiculos:
        if veiculo["cliente_id"] == id_cliente:
            encontrou_veiculo = True
            print( f"- {veiculo['marca']} {veiculo['modelo']} | Placa: {veiculo['placa']}"
            )

    if encontrou_veiculo is None:
        print("Nenhum veículo vinculado.")


def atualizar_cliente():

    listar_clientes()
    if not clientes:
        return

    id_cliente = ler_int("Qual o ID do cliente que deseja atualizar? ")
    cliente = buscar_por_id(clientes, id_cliente)

    if cliente is None:
        print("Cliente nao encontrado!")
        return

    cliente["nome"] = ler_string("Digite o novo nome: ")
    cliente["telefone"] = ler_string("Digite o novo telefone: ")

    print("Cliente atualizado com sucesso!")


def deletar_cliente():
    listar_clientes()

    if not clientes:
        return

    id_cliente = ler_int("Qual o ID do cliente que deseja deletar? ")
    cliente = buscar_por_id(clientes, id_cliente)

    if cliente is None:
        print("Cliente não encontrado!")
        return
    for veiculo in veiculos:
        if veiculo["cliente_id"] == id_cliente:
            print("Esse cliente possui veículos cadastrados e não pode ser excluído!")
            return

    clientes.remove(cliente)
    print("Cliente deletado com sucesso!")

'''Menu Clientes'''
def menu_clientes():
    while True:
        print("=" * 30)
        print("Gerenciamento de clientes")
        print("=" * 30)
        opt_clientes = ler_int(
            "\n1 - Cadastrar cliente"
            "\n2 - Listar clientes"
            "\n3 - Consultar cliente"
            "\n4 - atualizar cliente"
            "\n5 - Deletar cliente"
            "\n0 - Voltar"
            "\nEscolha uma opção: "
        )

        if opt_clientes == 1:
            cadastrar_cliente()

        elif opt_clientes == 2:
            listar_clientes()

        elif opt_clientes == 3:
            consultar_cliente()

        elif opt_clientes == 4:
            atualizar_cliente()

        elif opt_clientes == 5:
            deletar_cliente()

        elif opt_clientes == 0:
            break

        else:
            print("Opção inválida!")



'''Veiculos'''
def cadastrar_veiculo():
    if not clientes:
        print("Cadastre o cliente antes de cadastrar o veículo!")
        return
    listar_clientes()

    id_cliente = ler_int("Qual o ID do proprietário do veículo? ")
    cliente = buscar_por_id(clientes, id_cliente)

    if cliente is None:
        print("Cliente nao encontrado!")
        return

    novo_id = gerar_id(veiculos)
    nova_marca = ler_string("Qual a marca do veículo? ")
    novo_modelo = ler_string("Qual o modelo do veículo? ")
    nova_placa = ler_string("Qual a placa do veículo? ")

    for veiculo in veiculos:
        if veiculo["placa"].lower() == nova_placa.lower():
            print("Já existe um veículo cadastrado com essa placa!")
            return

    novo_veiculo = {
        "id": novo_id,
        "cliente_id": id_cliente,
        "marca": nova_marca,
        "modelo": novo_modelo,
        "placa": nova_placa.upper()
    }

    veiculos.append(novo_veiculo)
    print(f"Veículo cadastrado no cliente {cliente['nome']}!")


def listar_veiculos():
    if not veiculos:
        print("Nenhum veículo cadastrado!")
        return

    print("=" * 30)
    print("Lista de veiculos")
    print("=" * 30)

    for veiculo in veiculos:
        cliente = buscar_por_id(clientes, veiculo["cliente_id"])

        if cliente is not None:
            nome_cliente = cliente["nome"]
        else:
            nome_cliente = "Cliente não encontrado"

        print("-" * 30)
        print(f"Id: {veiculo['id']}")
        print(f"marca: {veiculo['marca']}")
        print(f"modelo: {veiculo['modelo']}")
        print(f"placa: {veiculo['placa']}")
        print(f"dono do carro: {nome_cliente}")

def atualizar_veiculo():
    listar_veiculos()

    if not veiculos:
        return

    id_veiculo = ler_int("Qual o ID do veículo que deseja atualizar? ")
    veiculo = buscar_por_id(veiculos, id_veiculo)

    if veiculo is None:
        print("Veiculo nao encontrado!")
        return

    veiculo["marca"] = ler_string("Digite a nova marca: ")
    veiculo["modelo"] = ler_string("Digite o novo modelo: ")
    veiculo["placa"] = ler_string("Digite a nova placa: ").upper()

    print("Veiculo atualizado com sucesso!")

def deletar_veiculo():

    listar_veiculos()
    if not veiculos:
        return

    id_veiculo = ler_int("Qual o ID do veículo que deseja deletar? ")
    veiculo = buscar_por_id(veiculos, id_veiculo)

    if veiculo is None:
        print("veiculo não encontrado!")
        return

    for ordem in ordem_servico:
        if ordem["veiculo_id"] == id_veiculo:
            print("Esse veículo tem oS e nao pode ser apagado!")
            return

    veiculos.remove(veiculo)
    print("Veículo deletado com sucesso!")

'''Menu veicuos'''

def menu_veiculos():
    while True:
        print("=" * 30)
        print("Gerenciamento de veiculos")
        print("=" * 30)

        opt_veiculos = ler_int(
            "\n1 - Cadastrar veículo"
            "\n2 - Listar veículos"
            "\n3 - Atualizar veículo"
            "\n4 - Excluir veículo"
            "\n0 - Voltar"
            "\nEscolha uma opção: "
        )

        if opt_veiculos == 1:
            cadastrar_veiculo()

        elif opt_veiculos == 2:
            listar_veiculos()

        elif opt_veiculos == 3:
            atualizar_veiculo()

        elif opt_veiculos == 4:
            deletar_veiculo()

        elif opt_veiculos == 0:
            break

        else:
            print("Opcao Invalida!")

'''GErenciar OS'''

def abrir_os():
    if not clientes:
        print("Nao existem clientes cadastrados!")
        return

    if not veiculos:
        print("Nao existem veículos cadastrados!")
        return

    listar_clientes()

    id_cliente = ler_int("Qual o ID do cliente? ")
    cliente = buscar_por_id(clientes, id_cliente)

    if cliente is None:
        print("Cliente nao encontrado!")
        return

    veiculos_cliente = []

    print("Veículos desse cliente:")

    for veiculo in veiculos:
        if veiculo["cliente_id"] == id_cliente:
            veiculos_cliente.append(veiculo)

            print(
                f"id: {veiculo['id']} | "
                f"{veiculo['marca']} {veiculo['modelo']} | "
                f"Placa: {veiculo['placa']}"
            )

    if not veiculos_cliente:
        print("Esse cliente nao tem veículos cadastrados!")
        return

    id_veiculo = ler_int("Qual o ID do veículo? ")

    veiculo_escolhido = None

    for veiculo in veiculos_cliente:
        if veiculo["id"] == id_veiculo:
            veiculo_escolhido = veiculo
            break

    if veiculo_escolhido is None:
        print("O veiculo informado não pertence a esse cliente!")
        return

    diagnostico = ler_string("Digite o diagnostico inicial: ")

    nova_os = {
        "id": gerar_id(ordem_servico),
        "cliente_id": id_cliente,
        "veiculo_id": id_veiculo,
        "diagnostico": diagnostico,
        "pecas": [],
        "servicos": [],
        "status": "em_analise",
        "data_abertura": datetime.datetime.now().strftime("%d/%m/%Y %H:%M"),
        "data_conclusao": None,
        "valor_total": 0.0
    }

    ordem_servico.append(nova_os)
    print(f"Ordem de Serviço número {nova_os['id']} aberta com sucesso!")



def listar_os():
    if not ordem_servico:
        print("Nenhuma ordem de serviço cadastrada!")
        return

    print("=" * 30)
    print("Ordesn de Servicos")
    print("=" * 30)

    for ordem in ordem_servico:
        cliente = buscar_por_id(clientes, ordem["cliente_id"])
        veiculo = buscar_por_id(veiculos, ordem["veiculo_id"])

        print("-" * 30)
        print(f"OS: {ordem['id']}")

        if cliente is not None:
            print(f"Cliente: {cliente['nome']}")

        if veiculo is not None:
            print(
                f"Veículo: {veiculo['marca']} "
                f"{veiculo['modelo']} - {veiculo['placa']}"
            )

        print(f"Diagnostico: {ordem['diagnostico']}")
        print(f"status: {ordem['status']}")
        print(f"Data de abertura: {ordem['data_abertura']}")
        print(f"valor total: R${ordem['valor_total']:.2f}")


def adicionar_peca_os():
    listar_os()

    if not ordem_servico:
        return

    id_os = ler_int("Qual o ID da Ordem de Serviço? ")
    ordem = buscar_por_id(ordem_servico, id_os)

    if ordem is None:
        print("Ordem de Servico nao encontrada!")
        return

    if ordem["status"] == "concluida":
        print("Não é possível alterar uma OS concluída!")
        return

    listar_pecas()
    id_peca = ler_int("Qual o ID da peça necessária? ")
    peca = buscar_por_id(pecas, id_peca)

    if peca is None:
        print("Peca não encontrada!")
        return

    if peca["status"] == "descontinuada":
        print("Essa peca foi descontinuada!")
        return

    quantidade = ler_int("Qual a quantidade necessária? ")

    if quantidade == 0:
        print("A quantidade precisa ser maior que zero!")
        return

    if quantidade > peca["quantidade"]:
        print("Quantidade menor no estoque!")
        return

    item_peca = {
        "peca_id": id_peca,
        "quantidade": quantidade,
        "valor_unitario": peca["valor"],
        "aprovada": False,
        "utilizada": False
    }

    ordem["pecas"].append(item_peca)

    print("Peça adicionada ao orçamento!")


def adicionar_servico_os():
    listar_os()

    if not ordem_servico:
        return

    id_os = ler_int("Qual o ID da Ordem de Serviço? ")

    ordem = buscar_por_id(ordem_servico, id_os)

    if ordem is None:
        print("Ordem de Serviço não encontrada!")
        return

    if ordem["status"] == "concluida":
        print("Não é possível alterar uma OS concluída!")
        return

    listar_servicos()

    id_servico = ler_int("Qual o ID do serviço? ")

    servico = buscar_por_id(servicos, id_servico)

    if servico is None:
        print("Serviço não encontrado!")
        return

    if servico["status"] != "ativo":
        print("Esse serviço está inativo!")
        return

    horas = ler_float("Quantas horas serão necessárias? ")

    if horas == 0:
        print("A quantidade de horas precisa ser maior que zero!")
        return

    item_servico = {
        "servico_id": id_servico,
        "horas": horas,
        "valor_hora": servico["valor_hora"],
        "aprovado": False,
        "realizado": True
    }

    ordem["servicos"].append(item_servico)

    print("Serviço adicionado ao orçamento!")

def calcular_total_os(ordem):
    total_pecas = 0
    total_servicos = 0

    for item in ordem["pecas"]:
        if item["aprovada"]:
            subtotal = item["valor_unitario"] * item["quantidade"]
            total_pecas += subtotal

    for item in ordem["servicos"]:
        if item["aprovado"] and item["realizado"]:
            subtotal = item["valor_hora"] * item["horas"]
            total_servicos += subtotal

    ordem["valor_total"] = total_pecas + total_servicos

    return ordem["valor_total"]

def mostrar_orcamento():
    listar_os()

    if not ordem_servico:
        return

    id_os = ler_int("Qual o ID da Ordem de Serviço? ")

    ordem = buscar_por_id(ordem_servico, id_os)

    if ordem is None:
        print("Ordem de Serviço não encontrada!")
        return

    cliente = buscar_por_id(clientes, ordem["cliente_id"])
    veiculo = buscar_por_id(veiculos, ordem["veiculo_id"])

    print("=" * 50)
    print(f"ORÇAMENTO DA OS {ordem['id']}")
    print("=" * 50)

    if cliente is not None:
        print(f"Cliente: {cliente['nome']}")

    if veiculo is not None:
        print(
            f"Veículo: {veiculo['marca']} "
            f"{veiculo['modelo']} - {veiculo['placa']}"
        )

    print(f"Diagnóstico: {ordem['diagnostico']}")

    total_pecas = 0
    total_servicos = 0

    print("\nPEÇAS:")

    if not ordem["pecas"]:
        print("Nenhuma peça adicionada.")

    for item in ordem["pecas"]:
        peca = buscar_por_id(pecas, item["peca_id"])

        subtotal = item["valor_unitario"] * item["quantidade"]
        total_pecas += subtotal

        nome_peca = "Peça não encontrada"

        if peca is not None:
            nome_peca = peca["nome"]

        print(
            f"{nome_peca} | "
            f"{item['quantidade']} x R$ {item['valor_unitario']:.2f} "
            f"= R$ {subtotal:.2f}"
        )

    print("\nSERVIÇOS:")

    if not ordem["servicos"]:
        print("Nenhum serviço adicionado.")

    for item in ordem["servicos"]:
        servico = buscar_por_id(servicos, item["servico_id"])

        subtotal = item["valor_hora"] * item["horas"]
        total_servicos += subtotal

        nome_servico = "Serviço não encontrado"

        if servico is not None:
            nome_servico = servico["nome"]

        print(
            f"{nome_servico} | "
            f"{item['horas']} horas x R$ {item['valor_hora']:.2f} "
            f"= R$ {subtotal:.2f}"
        )

    total_orcamento = total_pecas + total_servicos

    print("-" * 50)
    print(f"TOTAL DO ORÇAMENTO: R$ {total_orcamento:.2f}")

def aprovar_orcamento():
    mostrar_orcamento()

    id_os = ler_int("Qual o ID da Ordem de Serviço? ")

    ordem = buscar_por_id(ordem_servico, id_os)

    if ordem is None:
        print("Ordem de Serviço não encontrada!")
        return

    if ordem["status"] == "concluida":
        print("Essa OS já foi concluída!")
        return

    opcao = ler_int(
        "\n1 - Aprovar orçamento"
        "\n2 - Recusar orçamento"
        "\nEscolha: "
    )

    if opcao == 1:
        for item in ordem["pecas"]:
            peca = buscar_por_id(pecas, item["peca_id"])

            if peca is None:
                print("Uma das peças não foi encontrada!")
                return

            if item["quantidade"] > peca["quantidade"]:
                print(f"Estoque insuficiente da peça {peca['nome']}!")
                return

        for item in ordem["pecas"]:
            item["aprovada"] = True

        for item in ordem["servicos"]:
            item["aprovado"] = True

        ordem["status"] = "aprovada"

        calcular_total_os(ordem)

        print("Orçamento aprovado!")

    elif opcao == 2:
        ordem["status"] = "recusada"
        print("Orçamento recusado!")

    else:
        print("Opção inválida!")

def concluir_os():
    listar_os()

    if not ordem_servico:
        return

    id_os = ler_int("Qual o ID da Ordem de Serviço que deseja concluir? ")

    ordem = buscar_por_id(ordem_servico, id_os)

    if ordem is None:
        print("Ordem de Serviço não encontrada!")
        return

    if ordem["status"] != "aprovada":
        print("Somente uma OS aprovada pode ser concluída!")
        return

    for item in ordem["pecas"]:
        if item["aprovada"]:
            peca = buscar_por_id(pecas, item["peca_id"])

            if peca is None:
                print("Uma das peças da OS não foi encontrada!")
                return

            if item["quantidade"] > peca["quantidade"]:
                print(f"Estoque insuficiente da peça {peca['nome']}!")
                return

    for item in ordem["pecas"]:
        if item["aprovada"]:
            peca = buscar_por_id(pecas, item["peca_id"])

            peca["quantidade"] -= item["quantidade"]
            item["utilizada"] = True

            verificar_peca(peca)

    calcular_total_os(ordem)

    ordem["status"] = "concluida"
    ordem["data_conclusao"] = datetime.datetime.now().strftime(
        "%d/%m/%Y %H:%M"
    )

    print("Ordem de Serviço concluída com sucesso!")
    print(f"Valor final: R$ {ordem['valor_total']:.2f}")
    print(f"Data de conclusão: {ordem['data_conclusao']}")

'''Menu ordem de servico'''
def menu_os():
    while True:
        print("=" * 50)
        print("GERENCIAMENTO DE ORDENS DE SERVIÇO")
        print("=" * 50)

        opt_os = ler_int(
            "\n1 - Abrir Ordem de Serviço"
            "\n2 - Listar Ordens de Serviço"
            "\n3 - Adicionar peça à OS"
            "\n4 - Adicionar serviço à OS"
            "\n5 - Mostrar orçamento"
            "\n6 - Aprovar ou recusar orçamento"
            "\n7 - Concluir Ordem de Serviço"
            "\n0 - Voltar"
            "\nEscolha uma opção: "
        )

        if opt_os == 1:
            abrir_os()

        elif opt_os == 2:
            listar_os()

        elif opt_os == 3:
            adicionar_peca_os()

        elif opt_os == 4:
            adicionar_servico_os()

        elif opt_os == 5:
            mostrar_orcamento()

        elif opt_os == 6:
            aprovar_orcamento()

        elif opt_os == 7:
            concluir_os()

        elif opt_os == 0:
            break

        else:
            print("Opcao invalida!")

'''Menu principal'''

def menu_principal():
    while True:
        print("="*30)
        print("Oficina Do Bleidson")
        print("="*30)

        opt_principal = ler_int("\n1 - Gerenciar Peças"
                                "\n2 - Gerenciar Servicos"
                                "\n3 - Gerenciar clientes"
                                "\n4 - Gerenciar veiculos"
                                "\n5 - Gerenciar" 
                                "\n0 - Encerrar")

        if opt_principal == 1:
            menu_pecas()
        elif opt_principal == 2:
            menu_services()
        elif opt_principal == 3:
            menu_clientes()
        elif opt_principal == 4:
            menu_veiculos()
        elif opt_principal == 5:
            menu_os()
        elif opt_principal == 0:
            print("Sistema Encerrado!")
            break
        else:
            print("Opcao Invalida!")



menu_principal()        