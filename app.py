
import mysql.connector
from crud import Crud

conexao = mysql.connector.connect(
    host='localhost',
    user='root',
    database='cadastro'
)

cursor = conexao.cursor()

a = Crud()

comando = a.unir()

print(comando)

cursor.execute(comando)

resultado = cursor.fetchall()

for i in resultado:
    print(i)

cursor.close()
conexao.close()
