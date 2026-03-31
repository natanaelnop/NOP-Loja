import mysql.connector as mysql
import menu
import os
from dotenv import load_dotenv

load_dotenv()
senha = os.getenv("DB_PASSWORD")

#instalar biblioteca (guarda senha BD): pip install python-dotenv

try:
    conexao = mysql.connect(host="localhost", user="root", password=senha, database="loja")
    cursor = conexao.cursor(buffered=True)

except mysql.Error as erro:
        print(f"Erro no MySQL: {erro}. Configure a senha no arquivo (.env)")


menu.menu_principal()