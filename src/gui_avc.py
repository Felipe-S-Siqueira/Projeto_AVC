import tkinter as tk
from tkinter import ttk, messagebox
import requests
import matplotlib.pyplot as plt

API_URL = "http://127.0.0.1:8000/predict"

# --- Janela principal ---
janela = tk.Tk()
janela.title("Analisador de Risco de AVC")
janela.geometry("750x620")
janela.resizable(False, False)

style = ttk.Style()
style.configure("TLabel", font=("Arial", 10))
style.configure("TButton", font=("Arial", 10, "bold"))

# --- Variáveis dos campos ---
genero_var = tk.StringVar()
idade_var = tk.StringVar()
hipertensao_var = tk.StringVar()
cardiopatia_var = tk.StringVar()
casado_var = tk.StringVar()
trabalho_var = tk.StringVar()
residencia_var = tk.StringVar()
glicose_var = tk.StringVar()
bmi_var = tk.StringVar()
fumante_var = tk.StringVar()

# --- Função para enviar dados à IA ---
def gerar_resultado():
    try:
        dados = {
            "gender": 1 if genero_var.get() == "Masculino" else 0,
            "age": float(idade_var.get()),
            "hypertension": 1 if hipertensao_var.get() == "Sim" else 0,
            "heart_disease": 1 if cardiopatia_var.get() == "Sim" else 0,
            "work_type": ["Empregado Privado", "Autônomo", "Servidor Público", "Criança", "Nunca Trabalhou"].index(trabalho_var.get()),
            "Residence_type": 1 if residencia_var.get() == "Urbana" else 0,
            "avg_glucose_level": float(glicose_var.get()),
            "bmi": float(bmi_var.get()),
            "smoking_status": ["Ex-fumante", "Nunca fumou", "Fuma", "Desconhecido"].index(fumante_var.get())
        }

        resposta = requests.post(API_URL, json=dados)
        if resposta.status_code != 200:
            raise Exception(f"Erro na comunicação com a API ({resposta.status_code})")

        resultado = resposta.json()
        risco = resultado["stroke_risk"]
        prob = resultado["probability"]

        msg = f"Probabilidade estimada: {prob:.2f}%\n"
        msg += "⚠️ Alto risco de AVC!" if risco == 1 else "✅ Risco baixo de AVC."

        messagebox.showinfo("Resultado da Análise", msg)

        # Exibir gráfico opcional
        if messagebox.askyesno("Gráfico", "Deseja visualizar o gráfico de probabilidade?"):
            plt.figure(figsize=(4, 4))
            plt.bar(["Sem Risco", "Com Risco"], [100 - prob, prob], color=["#66bb6a", "#ef5350"])
            plt.ylabel("Probabilidade (%)")
            plt.title("Distribuição de Risco de AVC")
            plt.tight_layout()
            plt.show()

    except ValueError:
        messagebox.showerror("Erro", "Preencha todos os campos corretamente antes de gerar o resultado.")
    except Exception as e:
        messagebox.showerror("Erro", f"Ocorreu um problema: {e}")

# --- Função auxiliar para criar campos ---
def criar_linha(rotulo, var, opcoes=None):
    linha = ttk.Frame(frame)
    linha.pack(fill="x", pady=5)
    ttk.Label(linha, text=rotulo, width=30).pack(side="left")
    if opcoes:
        ttk.Combobox(linha, textvariable=var, values=opcoes, width=30, state="readonly").pack(side="left")
    else:
        ttk.Entry(linha, textvariable=var, width=32).pack(side="left")

# --- Layout principal ---
frame = ttk.Frame(janela, padding=20)
frame.pack(pady=10, fill="x")

# Campos do formulário
criar_linha("Gênero:", genero_var, ["Masculino", "Feminino"])
criar_linha("Idade:", idade_var)
criar_linha("Hipertensão:", hipertensao_var, ["Sim", "Não"])
criar_linha("Doença Cardíaca:", cardiopatia_var, ["Sim", "Não"])
criar_linha("Tipo de Trabalho:", trabalho_var, ["Empregado Privado", "Autônomo", "Servidor Público", "Criança", "Nunca Trabalhou"])
criar_linha("Tipo de Residência:", residencia_var, ["Urbana", "Rural"])
criar_linha("Nível de Glicose:", glicose_var)
criar_linha("IMC (BMI):", bmi_var)
criar_linha("Status de Fumo:", fumante_var, ["Ex-fumante", "Nunca fumou", "Fuma", "Desconhecido"])

# --- Botões ---
botoes_frame = ttk.Frame(janela)
botoes_frame.pack(pady=15)
ttk.Button(botoes_frame, text="Gerar Resultado", command=gerar_resultado).pack(side="left", padx=5)
ttk.Button(botoes_frame, text="Sair", command=janela.destroy).pack(side="left", padx=10)

janela.mainloop()
