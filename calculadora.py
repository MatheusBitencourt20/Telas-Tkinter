import customtkinter as ctk
from tkinter import messagebox

# Configuração da aparência
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

# Janela principal
app = ctk.CTk()
app.title("Calculadora CTk")
app.geometry("360x620")
app.resizable(False, False)

# Variável do visor
expressao = ""

# Funções
def adicionar(valor):
    global expressao
    expressao += str(valor)
    visor.configure(state="normal")
    visor.delete(0, "end")
    visor.insert(0, expressao)
    visor.configure(state="readonly")


def calcular():
    global expressao
    try:
        resultado = str(eval(expressao))
        visor.configure(state="normal")
        visor.delete(0, "end")
        visor.insert(0, resultado)
        visor.configure(state="readonly")
        expressao = resultado
    except:
        messagebox.showerror("Erro", "Conta inválida")
        limpar()


def limpar():
    global expressao
    expressao = ""
    visor.configure(state="normal")
    visor.delete(0, "end")
    visor.configure(state="readonly")


def apagar():
    global expressao
    expressao = expressao[:-1]
    visor.configure(state="normal")
    visor.delete(0, "end")
    visor.insert(0, expressao)
    visor.configure(state="readonly")


# Frame principal
frame = ctk.CTkFrame(app, corner_radius=20)
frame.pack(padx=20, pady=20, fill="both", expand=True)

# Título
titulo = ctk.CTkLabel(
    frame,
    text="Calculadora",
    font=("Arial", 28, "bold")
)
titulo.pack(pady=(15, 10))

# Visor
visor = ctk.CTkEntry(
    frame,
    width=300,
    height=60,
    font=("Arial", 28),
    justify="right",
    state="readonly",
    corner_radius=15
)
visor.pack(pady=15)

# Frame dos botões
botoes = ctk.CTkFrame(frame, fg_color="transparent")
botoes.pack(pady=10)

# Lista dos botões
lista_botoes = [
    ["C", "⌫", "/", "*"],
    ["7", "8", "9", "-"],
    ["4", "5", "6", "+"],
    ["1", "2", "3", "="],
    ["0", ".", "(", ")"]
]

# Criar botões
for linha in range(len(lista_botoes)):
    for coluna in range(len(lista_botoes[linha])):

        texto = lista_botoes[linha][coluna]

        # Funções especiais
        if texto == "C":
            comando = limpar

        elif texto == "⌫":
            comando = apagar

        elif texto == "=":
            comando = calcular

        else:
            comando = lambda x=texto: adicionar(x)

        # Cor dos operadores
        cor = "#1f6aa5"

        if texto in ["+", "-", "*", "/", "="]:
            cor = "#ff8800"

        if texto in ["C", "⌫"]:
            cor = "#cc3333"

        botao = ctk.CTkButton(
            botoes,
            text=texto,
            width=65,
            height=65,
            font=("Arial", 22, "bold"),
            corner_radius=15,
            fg_color=cor,
            hover_color="#444444",
            command=comando
        )

        botao.grid(row=linha, column=coluna, padx=6, pady=6)

# Rodar programa
app.mainloop()