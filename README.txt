## Sobre o projeto

Durante meus estudos sobre redes de computadores, percebi que uma das coisas que mais me incomodava era precisar mover arquivos da minha máquina virtual para o sistema operacional principal. Claro, existem soluções muito melhores, mais rápidas, mais seguras e provavelmente criadas por pessoas muito mais inteligentes do que eu. 😅

Mas como eu estava estudando protocolos de rede, sockets, TCP e UDP, resolvi transformar esse pequeno problema em uma oportunidade de aprendizado.

O resultado foi este projeto: uma aplicação simples capaz de criar comunicação entre máquinas utilizando TCP e UDP, além de permitir a transferência de arquivos através da rede.

O objetivo principal nunca foi criar o próximo grande software de compartilhamento de arquivos, mas sim aprender mais sobre redes na prática, entender melhor como clientes e servidores se comunicam e, de quebra, facilitar um pouco a minha vida quando eu precisasse mover arquivos entre ambientes diferentes.

Quem sabe no futuro ele não evolui para algo realmente útil para a comunidade? Por enquanto, ele é principalmente um laboratório de aprendizado que resolveu um problema pessoal no caminho. 🚀

---

## Funcionalidades atuais

* Servidor TCP
* Cliente TCP
* Cliente UDP
* Transferência de arquivos via TCP
* Comunicação entre máquinas na mesma rede ou através da internet (com configuração adequada)

---

## Configuração

Antes de executar o programa, algumas configurações precisam ser realizadas.

### Endereço IP e Porta

Nas linhas **10, 34, 58 e 71**, altere os valores de IP e Porta para corresponderem ao computador que atuará como servidor.

Exemplo:


client.connect(("192.168.1.150", 49152))


Neste exemplo:

* `192.168.1.150` é o IP da máquina servidora.
* `49152` é a porta utilizada para comunicação.

### Importante

Se a comunicação ocorrer apenas dentro da rede local (LAN), basta utilizar o IP local da máquina servidora.

Caso utilize um IP externo (internet), será necessário:

* Abrir a porta utilizada no roteador (Port Forwarding);
* Garantir que o firewall permita as conexões;
* Utilizar o IP público correto da máquina servidora.

---

### Diretório de salvamento do arquivo recebido

Na linha **30**, altere o local onde o arquivo recebido será salvo:

file = open("C:/Users/Joao/Downloads/arquivo_recebido.txt", "w")

O arquivo enviado pelo cliente será salvo nesse caminho.

Escolha qualquer diretório que exista no seu computador e no qual você tenha permissão de escrita.

---

### Diretório do arquivo que será enviado

Na linha **72**, altere o caminho do arquivo que deseja transferir:

file = open("C:/Users/Joao/Documents/relatorio.txt", "r")

Nesse caso, o programa irá procurar o arquivo nesse diretório e enviá-lo para a máquina conectada.

Certifique-se de que o arquivo realmente exista nesse local antes de iniciar a transferência.

---

## Aviso

Este projeto foi criado com foco em aprendizado.

Provavelmente existem dezenas de maneiras melhores de resolver o problema que originou este software. O objetivo aqui foi estudar protocolos de rede, sockets, comunicação cliente-servidor e transferência de arquivos na prática.

Se ele ajudar alguém a aprender redes ou até mesmo a mover um arquivo da VM sem passar raiva, então a missão já foi cumprida. 😄

