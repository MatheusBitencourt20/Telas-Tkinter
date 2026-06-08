import tkinter as tk
from tkinter import messagebox

def adicionar():
    tkeprods.insert(tk.END, tkedesc.get())
    messagebox.showinfo("Avisso!", "Registro Salvo com sucesso")
    tkedesc.delete(0, 'end')
    tkedesc.focus()

def limpar():
    tkeprods.delete(0, tk.END)
    tkedesc.focus()

def tabuada():
    tkeprods.insert(tk.END, tkedesc.get())
    numero = int(tkedesc.get())

    for i in range(1,11):
        resultado = f"{numero} x {i} = {numero * i}"
        tkeprods.insert(tk.END, resultado)
    messagebox.showinfo("Aviso", "Tabuada gerada com sucesso")
    tkedesc.delete(0, 'end')
    tkedesc.focus()
tela = tk.Tk()
tela.geometry("500x550")
tela.title("Cadastro")

lbldesc = tk.Label(tela, text="Descrição")
lbldesc.pack()

tkedesc = tk.Entry(tela)
tkedesc.pack()

tkeprods = tk.Listbox(tela, width=50, height=25)
tkeprods.pack()

btnadicionar = tk.Button(tela, text="Adicionar", command=adicionar)
btnadicionar.pack()

btnlimpar = tk.Button(tela, text="Limpar", command=limpar)
btnlimpar.pack()

btntabuada = tk.Button(tela, text="Gerar Tabuada", command=tabuada)
btntabuada.pack()

tela.mainloop()