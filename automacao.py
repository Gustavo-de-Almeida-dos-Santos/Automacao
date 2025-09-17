import pyautogui
import time
import pandas as pd
CAMINHO_DO_FORMULARIO = "https://docs.google.com/forms/d/e/1FAIpQLSfVBPh_Q9mOG68Vvj9caE0OoiMuayHvRH7B69vsLj3gEZnStw/viewform"

# Ajuste o tempo de pausa entre ações
pyautogui.PAUSE = 0.5

def tempo_de_descanso(segundos=3): 
    time.sleep(segundos)

# Passo 1: Abrir o navegador e acessar o formulário
pyautogui.press("win")
pyautogui.write("chrome")
pyautogui.press("enter")

tempo_de_descanso()

pyautogui.click(x=1051, y=509) # escolhe a conta que fará login no google

tempo_de_descanso()

pyautogui.click(x=1282, y=680) # clica no botão "confirme que é você" 
# isso talvez nao seja necessário, caso não for ele não impactará em nada no código.

tempo_de_descanso()

pyautogui.write("123456789") # digita sua senha de login da conta

# Acessar o link do formulário

pyautogui.click(x=178, y=61)
pyautogui.write(CAMINHO_DO_FORMULARIO)
pyautogui.press("enter")
tempo_de_descanso(5)  # tempo extra para carregar o formulário

# Passo 2: Carregar a base de dados
tabela = pd.read_csv(r"C:\Users\User\OneDrive\Desktop\python\automacao\produtos.csv")

# Passo 3: Preencher e enviar o formulário para cada produto
for linha in tabela.index:
    # Clicar no primeiro campo (Código do produto)
    pyautogui.click(x=520, y=377)
    pyautogui.write(str(tabela.loc[linha, "codigo"]))
    pyautogui.press("tab")
    
    pyautogui.write(str(tabela.loc[linha, "marca"]))
    pyautogui.press("tab")
    
    pyautogui.write(str(tabela.loc[linha, "tipo"]))
    pyautogui.press("tab")
    
    pyautogui.write(str(tabela.loc[linha, "categoria"]))
    pyautogui.press("tab")
    
    pyautogui.write(str(tabela.loc[linha, "preco_unitario"]))
    pyautogui.press("tab")
    
    pyautogui.write(str(tabela.loc[linha, "custo"]))
    pyautogui.press("tab")

    obs = tabela.loc[linha, "obs"]
    if not pd.isna(obs):
        pyautogui.write(str(obs))
    
    # Pressiona tab até chegar no botão "Enviar" e envia
    pyautogui.press("tab")
    pyautogui.press("enter")

    tempo_de_descanso(3)  # Espera a tela de "resposta enviada"

    # Clicar em "Enviar outra resposta"
    pyautogui.click(x=534, y=245)
    tempo_de_descanso(3)

print("Formulário preenchido com sucesso para todos os produtos.")