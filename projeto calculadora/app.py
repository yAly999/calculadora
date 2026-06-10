import tkinter as tk
from tkinter import messagebox

def adicionar(valor):
    display.insert(tk.END, valor)


def limpar():
    display.delete(0, tk.END)


def calcular():
    try:
        expressao = display.get()
        expressao = expressao.replace('x', '*').replace('÷', '/')
        resultado = eval(expressao)
        limpar()
        display.insert(tk.END, str(resultado))
    except ZeroDivisionError:
        messagebox.showerror("ERRO", "Divisão por zero!")
        limpar()
    except Exception:
        messagebox.showerror("ERRO", "Expressão inválida!")
        limpar()

janela = tk.Tk()
janela.title("Calculadora Tabajara")
janela.geometry("360x520")
janela.resizable(False, False)
janela.configure(bg="#1c1c1e")

display = tk.Entry(janela, font=("Arial", 24), justify="right", bd=10, relief="flat", bg="#2c2c2e", fg="white")
display.grid(row=0, column=0, columnspan=4, padx=15, pady=20, sticky="nsew")

botoes = [
    'C', '±', '%', '÷',
    '7', '8', '9', 'x',
    '4', '5', '6', '-',
    '1', '2', '3', '+',
    '0', '.', '='
]

cor_numero = '#3a3a3c'
cor_operador = '#ff9500'
cor_especial = '#a6a6a6'
cor_texto_escura = '#000000'
cor_texto_clara = '#ffffff'

for i in range(4):
    janela.columnconfigure(i, weight=1)
for i in range(1, 6):
    janela.rowconfigure(i, weight=1)

row = 1
col = 0

for botao in botoes:
    if botao in ['C', '±', '%']:
        bg_cor = cor_especial
        fg_cor = cor_texto_escura
    elif botao in ['÷', 'x', '-', '+', '=']:
        bg_cor = cor_operador
        fg_cor = cor_texto_clara
    else:
        bg_cor = cor_numero
        fg_cor = cor_texto_clara

    if botao == 'C':
        comando = limpar
    elif botao == '=':
        comando = calcular
    else:
        comando = lambda v=botao: adicionar(v)

    btn = tk.Button(janela, text=botao, font=("Arial", 18, "bold"), bg=bg_cor, fg=fg_cor, 
                    relief="flat", activebackground=bg_cor, command=comando)

    if botao == '0':
        btn.grid(row=row, column=col, columnspan=2, padx=5, pady=5, sticky="nsew")
        col += 2
    else:
        btn.grid(row=row, column=col, padx=5, pady=5, sticky="nsew")
        col += 1

    if col > 3:
        col = 0
        row += 1

janela.mainloop()