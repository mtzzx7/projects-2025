import tkinter as tk
from tkinter import messagebox, ttk

# Função para realizar o cálculo
def calcular():
    try:
        num1 = float(entrada1.get())
        num2 = float(entrada2.get())
        operacao = operacao_var.get()

        if operacao == '+':
            resultado = num1 + num2
        elif operacao == '-':
            resultado = num1 - num2
        elif operacao == '*':
            resultado = num1 * num2
        elif operacao == '/':
            if num2 != 0:
                resultado = num1 / num2
            else:
                messagebox.showerror("Erro", "Divisão por zero!")
                return
        else:
            messagebox.showerror("Erro", "Operação inválida!")
            return

        resultado_label.config(text=f"Resultado: {resultado}")
        historico.insert(tk.END, f"{num1} {operacao} {num2} = {resultado}")
    except ValueError:
        messagebox.showerror("Erro", "Por favor, insira números válidos.")

# Criando a janela principal
janela = tk.Tk()
janela.title("Calculadora Estilizada")
janela.geometry("400x400")
janela.configure(bg="#f0f0f0")

# Estilo
estilo = ttk.Style()
estilo.configure("TButton", font=("Arial", 12), padding=6)
estilo.configure("TLabel", font=("Arial", 12), background="#f0f0f0")
estilo.configure("TEntry", font=("Arial", 12))

# Layout
ttk.Label(janela, text="Número 1:").pack(pady=5)
entrada1 = ttk.Entry(janela)
entrada1.pack(pady=5)

ttk.Label(janela, text="Número 2:").pack(pady=5)
entrada2 = ttk.Entry(janela)
entrada2.pack(pady=5)

ttk.Label(janela, text="Operação:").pack(pady=5)
operacao_var = tk.StringVar(janela)
operacao_var.set('+')
operacoes_menu = ttk.Combobox(janela, textvariable=operacao_var, values=['+', '-', '*', '/'], state="readonly")
operacoes_menu.pack(pady=5)

ttk.Button(janela, text="Calcular", command=calcular).pack(pady=10)

resultado_label = ttk.Label(janela, text="Resultado: ")
resultado_label.pack(pady=10)

ttk.Label(janela, text="Histórico de cálculos:").pack(pady=5)
historico = tk.Listbox(janela, height=8, font=("Courier", 10))
historico.pack(pady=5, fill=tk.BOTH, expand=True)

janela.mainloop()
