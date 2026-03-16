import tkinter as tk
import sqlite3

conexao = sqlite3.connect("clientes.db")
cursor = conexao.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS clientes(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    email TEXT,
    telefone TEXT           
)
""")

conexao.commit()

cliente_selecionado_id = None

def cadastrar_cliente():
    nome = entry_nome.get()
    email = entry_email.get()
    telefone = entry_telefone.get()

    cursor.execute("""
    INSERT INTO clientes (nome, email, telefone)
    VALUES (?, ?, ?)
    """, (nome, email, telefone))

    conexao.commit()
    entry_nome.delete(0, tk.END)
    entry_email.delete(0, tk.END)
    entry_telefone.delete(0, tk.END)

    listar_clientes()

def listar_clientes():
    lista_clientes.delete(0, tk.END)
    cursor.execute("SELECT ID, nome, telefone FROM clientes")
    clientes = cursor.fetchall()

    for cliente in clientes:
        texto = f"{cliente[0]} - {cliente[1]} - {cliente[2]}"
        lista_clientes.insert(tk.END, texto)

def excluir_cliente():
    indice = lista_clientes.curselection()
    if indice:
        cliente_selecionado = lista_clientes.get(indice)

        partes = cliente_selecionado.split(" - ")
        id_cliente = int(partes[0])

        cursor.execute("DELETE FROM clientes WHERE id = ?", (id_cliente,))

        conexao.commit()
        listar_clientes()

def selecionar_cliente(event):

    global cliente_selecionado_id

    indice = lista_clientes.curselection()
    if indice:
        cliente_selecionado = lista_clientes.get(indice)

        partes = cliente_selecionado.split(" - ")
        cliente_selecionado_id = int(partes[0])

        cursor.execute("SELECT nome, email, telefone FROM clientes WHERE id = ?", (cliente_selecionado_id,))
        cliente = cursor.fetchone()

        entry_nome.delete(0, tk.END)
        entry_email.delete(0, tk.END)
        entry_telefone.delete(0, tk.END)

        entry_nome.insert(0, cliente[0])
        entry_email.insert(0, cliente[1])
        entry_telefone.insert(0, cliente[2])

def editar_cliente():

    global cliente_selecionado_id

    if cliente_selecionado_id is not None:
        
        novo_nome = entry_nome.get()
        novo_email = entry_email.get()
        novo_telefone = entry_telefone.get()

        cursor.execute("""
        UPDATE clientes
        SET nome = ?, email = ?, telefone = ?
        WHERE id = ?
        """, (novo_nome, novo_email, novo_telefone, cliente_selecionado_id))

        conexao.commit()
        listar_clientes()

        entry_nome.delete(0, tk.END)
        entry_email.delete(0, tk.END)
        entry_telefone.delete(0, tk.END)

janela = tk.Tk()
janela.title("Sistema de Clientes")

largura = 300
altura = 500
largura_tela = janela.winfo_screenwidth()
altura_tela = janela.winfo_screenheight()
pos_x = int(largura_tela / 2 - largura / 2)
pos_y = int(altura_tela / 2 - altura / 2)
janela.geometry(f"{largura}x{altura}+{pos_x}+{pos_y}")

label_nome = tk.Label(janela, text="Nome")
label_nome.pack()
entry_nome = tk.Entry(janela)
entry_nome.pack(pady=10)

label_email = tk.Label(janela, text="Email")
label_email.pack()
entry_email = tk.Entry(janela)
entry_email.pack(pady=10)

label_telefone = tk.Label(janela, text="Telefone")
label_telefone.pack()
entry_telefone = tk.Entry(janela)
entry_telefone.pack(pady=10)

botao_cadastrar = tk.Button(janela, text="Cadastrar Cliente", command=cadastrar_cliente)
botao_cadastrar.pack(pady=10)

botao_excluir = tk.Button(janela, text="Excluir Cliente", command=excluir_cliente)
botao_excluir.pack(pady=5)

botao_editar = tk.Button(janela, text="Editar Cliente", command=editar_cliente)
botao_editar.pack(pady=5)

lista_clientes = tk.Listbox(janela, width=40)
lista_clientes.pack(pady=10)

lista_clientes.bind("<<ListboxSelect>>", selecionar_cliente)

listar_clientes()
janela.mainloop()