lista_pacientes = [] 

def cadastra_paciente(): #criei a função que cadastra pacientes
    novo_paciente = {} #criando novo paciente dentro da função de cadastrar paciente
    while True:
        nome = input("nome: \n")
        if nome.isalpha(): #se for letra
            novo_paciente["nome"] = nome
            break
        else:
            print("erro: digite apenas letras")
        
    while True:
        try:
            idade = int(input("Informe uma idade: \n"))
            novo_paciente["idade"] = idade
            break
        except ValueError:
            print("erro: digite apenas numeros inteiros")

    while True:
        hipertensao = input("hipertenso? (s/n) \n").lower()
        if hipertensao == "s": #se o usuario responder sim
            novo_paciente["hipertensao"] = True #armazena no dicionario true
            break
        elif hipertensao == "n":
            novo_paciente["hipertensao"] = False
            break
        else:
            print("Erro: responda apenas com 's' ou 'n'")
            
    while True:    
        diabetes = input("diabetico? (s/n) \n").lower()
        if diabetes == "s": #se o usuario responder sim
            novo_paciente["diabetes"] = True #armazena no dicionario true
            break
        elif diabetes == "n":
            novo_paciente["diabetes"] = False
            break
        else:
            print("Erro: responda apenas com 's' ou 'n'.")
            
    while True:
        try:   
            altura = float(input("altura: \n"))
            novo_paciente["altura"] = altura
            break
        except ValueError:
            print("erro: informe numeros validos")
    
    while True:
        try:
            peso = float(input("peso: \n"))
            novo_paciente["peso"] = peso
            break
        except ValueError:
            print("Erro: digite apenas numeros.")
    
    imc = novo_paciente["peso"]/novo_paciente["altura"]*novo_paciente["altura"]
    novo_paciente["imc"] = imc
    return novo_paciente #retorno a função

def exibe_pacientes():
    print("\n=== BANCO DE DADOS DE PACIENTES ===")
    for paciente_pronto in lista_pacientes:
        print(paciente_pronto["nome"])

def apaga_paciente():
    while True:
        print("Qual paciente deseja apagar? \n")
        for i, paciente in enumerate(lista_pacientes):
            print(i, paciente["nome"])
        try:
            escolha = int(input("informe um numero de paciente \n"))
            if escolha >= 0 and escolha < len(lista_pacientes):
                lista_pacientes.pop(escolha)
                print("paciente removido com sucesso")
        except ValueError:
            print("Escolha apenas numeros")

while True: # LOOP MESTRE
    
    opcao = 0
    print("bem-vindo ao menu, escolha o que fazer")
    escolha = int(input("escolha uma opcao de 1 a 5 \n"))

    if escolha == 1:
        print("\n--- NOVO CADASTRO ---")
    
        paciente_pronto = cadastra_paciente() #chamei a função e atribui a uma variavel

        lista_pacientes.append(paciente_pronto) #adicionei a variavel no dicionario
        print(f"{paciente_pronto['nome']} cadastrado(a) com sucesso")
    
        continuar = input("cadastrar outra pessoa? (s/n): \n").lower() #quebra do loop
        if continuar == "n":
            continue

    elif escolha == 2:
        exibe_pacientes()

    elif escolha == 3:
        apaga_paciente()