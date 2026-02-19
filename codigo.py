import pyautogui
import time
import pandas   

# pyautogui.click
# pyautogui.press
# pyautogui.write
# pyautogui.hotkey - para mais de uma tecla
# pyautogui.scroll(numero + para cima, - para baixo)
# for linha in lista_itens (index para uma linha ou columns para coluna)




# Passo 4: Cadastar pruduto
# Repetir passo 4

pyautogui.PAUSE=1   


# Passo 1: Abrir navegador
pyautogui.press("win")
pyautogui.write("google")
pyautogui.press("enter")
  
# Abrir o sistema da empresa
pyautogui.write("https://dlp.hashtagtreinamentos.com/python/intensivao/login")
pyautogui.press("enter")

# Passo 2: Fazer login
pyautogui.press("tab")
pyautogui.write(r"guilhermecardoso1202@gmail.com")
pyautogui.press("tab")
pyautogui.write("12345")
pyautogui.press("tab")
pyautogui.press("enter")
time.sleep(2)

# Passo 3 importar a base de produtos

pyautogui.press("tab")
tabela = pandas.read_csv(r"C:\Users\Guilherme Gutilão\Downloads\produtos.csv")
print(tabela)

time.sleep(1.5)
    
for linha in tabela.index:

#pyautogui.write(arquivo que quero ler.loc[linha, coluna])
#pyautogui.write(tabela.loc[linha, coluna])

    # Codigo do produto
    pyautogui.write(tabela.loc[linha, "codigo"])
    pyautogui.press("tab")

    # Marca
    pyautogui.write(tabela.loc[linha, "marca"])
    pyautogui.press("tab")

    # Tipo
    pyautogui.write(tabela.loc[linha, "tipo"])
    pyautogui.press("tab")

    # Categoria
    pyautogui.write(str(tabela.loc[linha, "categoria"]))
    pyautogui.press("tab")

    # Preço
    pyautogui.write(str(tabela.loc[linha, "preco_unitario"]))
    pyautogui.press("tab")

    # Custo
    pyautogui.write(str(tabela.loc[linha, "custo"]))
    pyautogui.press("tab")




    pyautogui.press("tab")
    pyautogui.press("enter")
    pyautogui.scroll(10000)
    pyautogui.click()
    time.sleep(1)
    pyautogui.press("tab")
    
# MOLO000251,Logitech,Mouse,1,25.95,6.50,

                

