import abastecimento, cadastro, consulta, abastecimento, venda
import mysql.connector as mysql
import os
from dotenv import load_dotenv

load_dotenv()
senha = os.getenv("DB_PASSWORD")

def menu_principal():
    try:
        conexao = mysql.connect(host="localhost", user="root", password=senha, database="loja")
        cursor = conexao.cursor(buffered=True)
    except mysql.Error as erro:
        print(f"Erro no MySQL: {erro}. Configure a senha no arquivo (.env)")

    print("Bem vindo ao sistema de gerenciamento de sua loja")
    print("1 - Visualizar todo o estoque")
    print("2 - Consultar produto por codigo")
    print("3 - Cadastrar novo produto")
    print("4 - Adicionar estoque")
    print("5 - Fazer uma venda")
    print("*** Qualquer tecla para sair\n")

    opcao = input("O que deseja fazer?")

    if opcao == '1':
        consulta.consultar_todo_estoque()
        continua = input("Deseja fazer algo mais? 1 - sim ou Qualquer tecla - nao\n")
        if continua == '1':
            menu_principal()
    elif opcao == '2':
        consulta.consulta_codigo()
        while True:
            novamente = input("Deseja consultar outro codigo? 1 - sim ou Qualquer tecla - nao\n")
            if novamente == '1':
                consulta.consulta_codigo()
            else:
                break
        continua = input("Deseja fazer algo mais? 1 - sim ou Qualquer tecla - nao\n")
        if continua == '1':
            menu_principal()
    elif opcao == '3':
        cadastro.cadastrar_produto()
        while True:
            novamente = input("Deseja cadastrar outro produto? 1 - sim ou Qualquer tecla - nao\n")
            if novamente == '1':
                cadastro.cadastrar_produto()
            else:
                break
        continua = input("Deseja fazer algo mais? 1 - sim ou Qualquer tecla - nao\n")
        if continua == '1':
            menu_principal()
    elif opcao == '4':
        abastecimento.abastecer()
        while True:
            novamente = input("Deseja adicionar estoque a outro produto? 1 - sim ou Qualquer tecla - nao\n")
            if novamente == '1':
                abastecimento.abastecer()
            else:
                break
        continua = input("Deseja fazer algo mais? 1 - sim ou Qualquer tecla - nao\n")
        if continua == '1':
            menu_principal()
    elif opcao == '5':
        venda.vender()
        while True:
            novamente = input("\nDeseja fazer outra venda? 1 - sim ou Qualquer tecla - nao\n")
            if novamente == '1':
                venda.vender()
            else:
                break
        continua = input("\nDeseja fazer algo mais? 1 - sim ou Qualquer tecla - nao\n")
        if continua == '1':
            menu_principal()
    else:
        print("Opcao invalida")

    cursor.close()
    conexao.close()