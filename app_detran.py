import os
import time
import base64
import random
from flask import Flask, render_template, request, send_file
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

app = Flask(__name__)

# Variáveis globais
driver = None
cpf_atual = ""

def iniciar_driver():
    global driver
    if driver:
        try: driver.quit()
        except: pass
        
    service = Service(ChromeDriverManager().install())
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")
    driver = webdriver.Chrome(service=service, options=options)

@app.route('/')
def index():
    return render_template('index.html', step=1)

@app.route('/iniciar', methods=['POST'])
def iniciar():
    global driver, cpf_atual
    cpf_atual = request.form.get('cpf')
    
    try:
        iniciar_driver()
        driver.get("https://sistemas-renach.detran.pa.gov.br/renach/renach-web/servicos/acompanhamentoPA/indexAcompanhamentoPA.jsf")
        wait = WebDriverWait(driver, 20)

        # Preenche CPF
        wait.until(EC.presence_of_element_located((By.ID, "formJSF:cpf"))).send_keys(cpf_atual)

        # Captura Captcha
        img_captcha = wait.until(EC.presence_of_element_located((By.XPATH, "//img[contains(@src, 'imagem')]")))
        driver.execute_script("arguments[0].scrollIntoView();", img_captcha)
        time.sleep(1)
        
        img_captcha.screenshot("captcha_server.png")
        
        return render_template('index.html', step=2, rand_val=random.random())

    except Exception as e:
        if driver: driver.quit()
        return render_template('index.html', step=1, msg=f"Erro: {str(e)}", msg_type="error")

@app.route('/imagem_captcha')
def get_image():
    return send_file("captcha_server.png", mimetype='image/png')

# --- NOVA ROTA PARA BAIXAR O ARQUIVO ---
@app.route('/baixar/<filename>')
def download_file(filename):
    # Envia o arquivo PDF para o navegador
    # as_attachment=False faz ele tentar abrir no navegador em vez de baixar direto
    return send_file(filename, as_attachment=False)

@app.route('/resolver', methods=['POST'])
def resolver():
    global driver
    codigo = request.form.get('captcha_code')
    
    try:
        wait = WebDriverWait(driver, 10)
        
        # Preenche captcha e confirma
        driver.find_element(By.ID, "formJSF:senha").send_keys(codigo)
        driver.find_element(By.XPATH, "//input[@value='Confirmar']").click()

        # Valida sucesso
        wait.until(EC.presence_of_element_located((By.XPATH, "//input[@value='Imprimir']")))
        time.sleep(2)

        # Gera PDF
        pdf_data = driver.execute_cdp_cmd("Page.printToPDF", {
            "printBackground": True, 
            "preferCSSPageSize": True
        })
        
        nome_arquivo = f"CNH_{cpf_atual}.pdf"
        with open(nome_arquivo, "wb") as f:
            f.write(base64.b64decode(pdf_data['data']))
            
        driver.quit()
        
        # AQUI MUDOU: Passamos o 'filename' para o HTML
        return render_template('index.html', step=3, filename=nome_arquivo, msg="Sucesso! Arquivo gerado.", msg_type="success")

    except Exception:
        driver.quit()
        return render_template('index.html', step=1, msg="Captcha incorreto ou erro no site.", msg_type="error")

if __name__ == '__main__':
    app.run(debug=True, port=5000)