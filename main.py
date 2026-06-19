import socket


def Servidor_TCP():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)


    try:
        # lembrar de mudar o ip para o do servidor
        server.bind(("IP", PORTA))
        server.listen(5)
        print("Server listening")
        client_socket, address = server.accept()
        print("Recebido por: " + address[0])

        while True:
            data = client_socket.recv(1024).decode()
            print(address[0] + ": " + data)
            client_socket.send(input("Mensagem: ").encode())


    except Exception as error:
        print(error)
        client_socket.close()

#lembrar de mudar o ip para o do servidor
def Server_Transferencia_TCP():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    file = open("ONDE SALVAR?", "w")

    try:
        # lembrar de mudar o ip para o do servidor
        server.bind(("IP", PORTA))
        server.listen(5)
        print("Server listening")
        client_socket, address = server.accept()
        print("Recebido por: " + address[0])


        data = client_socket.recv(1024).decode()
        file.write(data)

        client_socket.close()

    except Exception as error:
        print(error)
        client_socket.close()


#lembrar de mudar o ip para o do servidor
def Client_TCP():
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client.settimeout(10)

    try:
        # lembrar de mudar o ip para o do servidor
        client.connect(("IP", PORTA))
        client.send(b"Oi, tudo bem? tipo TCP\n\n\n")
        pacotes_recebidos = client.recv(1024).decode()
        print(pacotes_recebidos)

    except Exception as error:
        print(error)

#lembrar de mudar o ip para o do servidor
#lembrar de mudar o diretorio
def Client_Transferencia_TCP():
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    try:
        client.connect(("IP", PORTA))
        file = open("ONDE O ARQUIVO ESTA?", "r")
        data = file.read()
        file.close()
        client.send(data.encode())
        print("Arquivo enviado com sucesso")
        client.close()
    except Exception as error:
        print(error)

#criar o server
#lembrar de mudar o ip para o do servidor
def Client_UDP():
    client = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

    try:
        while True:
            msg = input("Mensagem ") + "\n"
            # lembrar de mudar o ip para o do servidor
            client.sendto(msg.encode(), ("127.0.0.1", 4433))
            data, sender = client.recvfrom(1024)
            retorno_resposta = print(sender[0] + ": " + data.decode())
            if data.decode() == "exit\n" or msg == "exit\n":
                break

        client.close()

    except:
        print("Ocorreu um erro")



print("digite o protocolo a fazer \n")
print("1- Server TCP")
print("2- Server Trasnferir arquivos via TCP")
print("-----------------------------------------")
print("3- Client TCP")
print("4- Client Trasnferir arquivos via TCP")

opcao = input()

if opcao== "1":
    Servidor_TCP()

elif opcao== "2":
    Server_Transferencia_TCP()

elif opcao == "3":
    Client_TCP()

elif opcao == "4":
    Client_Transferencia_TCP()

elif opcao == "5":
    Client_UDP()