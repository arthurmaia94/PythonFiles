import sqlite3

# Conectar ao banco de dadods
conexao = sqlite3.connect("clientes.db")

# Criar cursor
cursor = conexao.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS clientes (
	id INTEGER PRIMARY KEY AUTOINCREMENT,
	nome TEXT NOT NULL,
	email TEXT NOT NULL,
	telefone TEXT
)
""")

conexao.commit()

# Operações do Sistema - CREATE

def cadastrar_clientes():
	nome = input("Nome: ")
	email = input("E-mail: ")
	telefone = input("Telefone: ")
	
	cursor.execute("""
	INSERT INTO clientes (nome, email, telefone)
	VALUES (?, ?, ?)
	""", (nome, email, telefone))
	
	conexao.commit()
	
	print("Cliente cadastrado com sucesso!")

# Operações do Sistema - READ

def listar_clientes():
	cursor.execute("SELECT * FROM clientes")
	clientes = cursor.fetchall()
	
	if not clientes:
		print("Nenhum cliente cadastrado.")
		return
		
	for cliente in clientes:
		print("------")
		print("ID: ", cliente[0])
		print("Nome: ", cliente[1])
		print("E-mail: ", cliente[2])
		print("Telefone: ", cliente[3])
		
# Operações do Sistema - UPDATE

def atualizar_cliente():
	listar_clientes()
	
	id_cliente = input("Informe o ID do cliente: ")
	
	nome = input("Novo Nome: ")
	email = input("Novo E-mail: ")
	telefone = input("Novo telefone: ")
	
	cursor.execute(""" 
	UPDATE clientes
	SET nome = ?, email = ?, telefone = ?
	WHERE id = ?
	""",(nome, email, telefone, id_cliente))
	
	conexao.commit()
	
	if cursor.rowcount > 0:
		print("Cliente atualizado com sucesso!")
	else:
		print("Cliente não encontrado.")
		
# Operações do Sistema - DELETE

def excluir_cliente():
	listar_clientes()
	
	id_cliente = input("Informe o ID para excluir: ")
	
	confirmar = input("Essa ação não pode ser revertida, deseja continuar? SIM ou NÂO: ")
	if confirmar == "SIM":
		cursor.execute("""
		DELETE FROM clientes
		WHERE id = ?
		""",(id_cliente))
	elif confirmar =="NÂO":
		print("Operação não realizada")
		return
	else:
		print("Opção inválida")
		
	conexao.commit()
	
	if cursor.rowcount > 0:
		print("Cliente exlcuido com sucesso!")
	else:
		print("Cliente não encontrado.")
		
# Menu de Opções do Sistema

while True:
	print("\n=== SISTEMA DE CLIENTES ===")
	print("1 - Cadastrar novo cliente")
	print("2 - Listar Clientes")
	print("3 - Atualizar/Editar Cadastro")
	print("4 - Excluir cliente")
	print("0 - Sair")
	
	opcao = input("\nEscolha uma opção: ")
	
	if opcao == "1":
		cadastrar_clientes()
		
	elif opcao == "2":
		listar_clientes()
	
	elif opcao == "3":
		atualizar_cliente()
		
	elif opcao == "4":
		excluir_cliente()
		
	elif opcao == "0":
		print("Encerrando o sistema...")
		break
		
	else:
		print("Opção inválida!")
		
conexao.close()
