import tkinter as tk
from tkinter import messagebox
import json



def gravar():
    registro = {
        "id": tkeid.get(),
        "nome": tkeNome.get(),
        "idade": int(tkeIdade.get()),
        "email": tkeemail.get()
    }

    try:
        with open("registro.json", "r", encoding="utf-8") as arquivo:
            registros = json.load(arquivo)
    except:
        registros = []

    registros.append(registro)

    with open("registro.json", "w", encoding="utf-8") as arquivo:
        json.dump(registros, arquivo, indent=4, ensure_ascii=False)

    messagebox.showinfo("Sucesso!!!", "Registro salvo com sucesso!")

    tkeid.delete(0, 'end')
    tkeNome.delete(0, 'end')
    tkeIdade.delete(0, 'end')
    tkeemail.delete(0, 'end')

    carregar_lista()
    tkeid.focus()


def pesquisar():
    try:
        with open("registro.json", "r", encoding="utf-8") as arquivo:
            registros = json.load(arquivo)

            pesquisar = tkePesquisa.get()
            for registro in registros:
                if (
                    pesquisar == str(registro["id"]) or
                    pesquisar == registro["nome"] or
                    pesquisar == str(registro["idade"]) or
                    pesquisar == registro["email"]
                ):
                    tkeid.delete(0, 'end')
                    tkeNome.delete(0, 'end')
                    tkeIdade.delete(0, 'end')
                    tkeemail.delete(0, 'end')

                    tkeid.insert(0, registro["id"])
                    tkeNome.insert(0, registro["nome"])
                    tkeIdade.insert(0, registro["idade"])
                    tkeemail.insert(0, registro["email"])

                    return
            messagebox.showwarning("Erro!!", "Cadastro não encontrado!")
    
    except:
        messagebox.showerror("Erro!!", "Cadastro não encontrado!")
    tkeid.focus()


def atualizar():
    try:
        with open("registro.json", "r", encoding="utf-8") as arquivo:
            registros = json.load(arquivo)

        for registro in registros:

            if registro["id"] == tkeid.get():

                registro["nome"] = tkeNome.get()
                registro["idade"] = int(tkeIdade.get())
                registro["email"] = tkeemail.get()

                break

        with open("registro.json", "w", encoding="utf-8") as arquivo:
            json.dump(registros, arquivo, indent=4, ensure_ascii=False)

        messagebox.showinfo("Sucesso!", "Registro atualizado!")
        tkeid.delete(0, 'end')
        tkeNome.delete(0, 'end')
        tkeIdade.delete(0, 'end')
        tkeemail.delete(0, 'end')
        tkePesquisa.delete(0, 'end')

    except:
        messagebox.showerror("Erro", "Erro ao atualizar!")

    carregar_lista()
    tkeid.focus()

def deletar():
    try:
        with open("registro.json", "r", encoding="utf-8") as arquivo:
            registros = json.load(arquivo)

        for registro in registros:
            if registro["id"] == tkeid.get():
                registros.remove(registro)
                break

        with open("registro.json", "w", encoding="utf-8") as arquivo:
            json.dump(registros, arquivo, indent=4, ensure_ascii=False)

        messagebox.showinfo("Sucesso!", "Registro deletado!")
        tkeid.delete(0, 'end')
        tkeNome.delete(0, 'end')
        tkeIdade.delete(0, 'end')
        tkeemail.delete(0, 'end')
        tkePesquisa.delete(0, 'end')

    except:
        messagebox.showerror("Erro!!", "Erro ao deletar o registro")

    carregar_lista()
    tkeid.focus()

def carregar_lista():
    listbox.delete(0, tk.END)

    try:
        with open("registro.json", "r", encoding="utf-8") as arquivo:
            registros = json.load(arquivo)

        for registro in registros:
            texto = (
                f"ID: {registro["id"]} | "
                f"NOME: {registro["nome"]} | "
                f"IDADE: {registro["idade"]} | "
                f"EMAIL: {registro["email"]} | "
            )
            listbox.insert(tk.END, texto)
    except:
        pass
    tkeid.focus()

tela = tk.Tk()
tela.geometry("500x690")

tela.title("Cadastrar Aluno")
lblid = tk.Label(tela, text="Id:")
lblid.pack(pady=(10,0))

tkeid = tk.Entry(tela)
tkeid.pack(pady=3, ipadx=50)

lblNome = tk.Label(tela, text="Nome:", )
lblNome.pack(pady=(10,0))

tkeNome = tk.Entry(tela)
tkeNome.pack(pady=3, ipadx=50)

lblIdade = tk.Label(tela, text="Idade:")
lblIdade.pack(pady=(10,0))

tkeIdade = tk.Entry(tela)
tkeIdade.pack(pady=3, ipadx=50)

lblemail = tk.Label(tela, text="email:")
lblemail.pack(pady=(10,0))

tkeemail = tk.Entry(tela)
tkeemail.pack(pady=3, ipadx=50)

btnGravar = tk.Button(tela,text="Gravar", command=gravar, bg="blue", fg="white", width=20, height=2)
btnGravar.pack(pady=(15, 5), ipadx=20)

btnAtualizar = tk.Button(tela, text="Atualizar", command=atualizar, bg="green", width=20, height=2)
btnAtualizar.pack(pady=5, ipadx=20)

btnDeletar = tk.Button(tela, text="Deletar", command=deletar, bg="red", width=20, height=2)
btnDeletar.pack(pady=5, ipadx=20)

lblPesquisa = tk.Label(tela, text="Pesquisar:")
lblPesquisa.pack(pady=(15, 0))

btnPesquisar = tk.Button(tela, text="Pesquisar", command=pesquisar, bg="yellow", width=20, height=2)
btnPesquisar.pack(pady=5, ipadx=20)

tkePesquisa = tk.Entry(tela)
tkePesquisa.pack(pady=5, ipadx=20)

listbox = tk.Listbox(tela, width=60, height=10)
listbox.pack()
tela.mainloop()