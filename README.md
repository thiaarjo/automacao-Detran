# Automação Web - Detran PA (Consulta CNH)

Este projeto é uma ferramenta de automação desenvolvida em **Python** para facilitar a consulta e download de documentos de habilitação (CNH) no portal do DETRAN-PA.

O sistema utiliza uma interface web local para intermediar a resolução de captchas, permitindo que o usuário resolva o desafio visualmente enquanto o script gerencia a navegação e a extração do PDF.

## Tecnologias Utilizadas

* **Python 3.x**
* **Selenium WebDriver**: Para automação do navegador.
* **Flask**: Para criar a interface gráfica (Front-end) local.
* **HTML/CSS**: Para o template de interação com o usuário.

## Funcionalidades

- [x] Acesso automatizado ao site do DETRAN-PA.
- [x] Interface Web amigável para inserção de CPF e resolução de Captcha.
- [x] Recorte inteligente da imagem do Captcha.
- [x] Geração e download automático do PDF (Renach) sem abrir janelas de impressão.

## Como rodar o projeto

### Pré-requisitos
* Python instalado.
* Google Chrome instalado.

### Instalação

1.  Clone o repositório:
    ```PS
    git clone [https://github.com/SEU_USUARIO/detran-pa-automation.git](https://github.com/SEU_USUARIO/detran-pa-automation.git)
    cd detran-pa-automation
    ```

2.  Instale as dependências:
    ```PS
    pip install -r requirements.txt
    ```

3.  Execute a aplicação:
    ```PS
    python app.py
    ```

4.  Abra o navegador e acesse:
    `http://127.0.0.1:5000`

## Aviso Legal

Este software foi desenvolvido para fins estritamente educacionais e de uso pessoal para facilitar o acesso aos próprios dados. O autor não se responsabiliza pelo uso indevido da ferramenta.

---
Desenvolvido por **Thiago Azevedo de Araujo**.