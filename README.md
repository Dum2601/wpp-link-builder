# WhatsApp Link Generator

<img width="1861" height="986" alt="image" src="https://github.com/user-attachments/assets/cf42bb3f-10e5-404a-9f24-76a264658a7b" />

**A simple web application for generating personalized WhatsApp links with pre-filled messages.**

[English](#english) | [Português](#português)

---

<a name="english"></a>
## 🇺🇸 English

### About

WhatsApp Link Generator is a lightweight web application that allows users to create personalized WhatsApp links with pre-filled messages.

Simply enter a phone number, write your message, and generate a link that redirects directly to a WhatsApp conversation. The recipient's conversation opens with the message ready to send.

The project aims to simplify communication, streamline interactions between individuals and businesses, and make sharing WhatsApp links easier.

### Features

- **Personalized links:** Generate WhatsApp links for any valid phone number.
- **Pre-filled messages:** Add a custom message to the generated link.
- **Text formatting:** Handle special characters and message formatting.
- **Direct access:** Open the generated link to start a WhatsApp conversation.
- **Simple interface:** Create links through an easy-to-use web form.

### Technologies

- Python
- FastAPI
- HTML5
- CSS3
- Jinja2
- Poetry

### Requirements

Before getting started, make sure you have installed:

- Python 3.14 or a compatible version specified in `pyproject.toml`.
- Poetry.

### Installation

1. Clone the repository:

   ```bash
   git clone https://github.com/Dum2601/wpp-link-builder.git
   ```

2. Navigate to the project directory

3. Install the dependencies:

   ```bash
   poetry install
   ```

### Running the application

Start the development server:

```bash
poetry run uvicorn src.controller.main:app --reload
```

Open your browser and access:

```text
http://127.0.0.1:8000
```

### How to use

1. Enter the recipient's phone number.
<img width="1861" height="986" alt="image" src="https://github.com/user-attachments/assets/6c3fa0d9-df3d-443f-bc39-f9fcd73d0ab1" />
2. Enter the message you want to include.
<img width="1861" height="986" alt="image" src="https://github.com/user-attachments/assets/adbaa7fb-f8ae-4269-9a96-70be97d6966f" />
3. Click **Generate Link**.
<img width="1861" height="986" alt="image" src="https://github.com/user-attachments/assets/5b99e62d-4b28-42d8-a26f-16ebc38d0179" />
4. Copy the generated link or click **Open WhatsApp** to access the conversation.

**Phone number format**

Use the international format with the country code and area code, containing digits only.

Example:

```text
5571999999999
```

Do not include spaces, parentheses, hyphens, or the `+` symbol.

### Project structure

```text
link-para-numero-wpp/
├── src/
│   ├── controller/
│   │   └── main.py
│   ├── model/
│   │   ├── text_std.py
│   │   └── url_char.py
│   └── view/
│       ├── index.html
│       ├── style.css
│       └── utils/
│           └── reset.css
├── poetry.lock
├── pyproject.toml
└── README.md
```

### Notes

- WhatsApp links use the official `wa.me` URL format.
- Generating a link does not automatically send the message. The user must send it through WhatsApp.
- The recipient must have a valid WhatsApp account.

---

<a name="português"></a>
## 🇧🇷 Português

### Sobre o projeto

O WhatsApp Link Generator é uma aplicação web leve que permite gerar links personalizados do WhatsApp com mensagens pré-preenchidas.

Basta informar um número de telefone, escrever a mensagem desejada e gerar um link que direciona diretamente para uma conversa no WhatsApp. Ao acessar o link, a mensagem estará pronta para ser enviada.

O objetivo do projeto é simplificar a comunicação, agilizar interações entre pessoas e empresas e facilitar o compartilhamento de links do WhatsApp.

### Funcionalidades

- **Links personalizados:** Geração de links para números de telefone válidos.
- **Mensagens pré-preenchidas:** Inclusão de mensagens personalizadas nos links.
- **Formatação de texto:** Tratamento de caracteres especiais e formatação das mensagens.
- **Acesso direto:** Abertura da conversa no WhatsApp por meio do link gerado.
- **Interface simples:** Criação de links por meio de um formulário intuitivo.

### Tecnologias utilizadas

- Python
- FastAPI
- HTML5
- CSS3
- Jinja2
- Poetry

### Requisitos

Antes de começar, certifique-se de ter instalado:

- Python 3.14 ou uma versão compatível especificada no `pyproject.toml`.
- Poetry.

### Instalação

1. Clone o repositório:

   ```bash
   git clone https://github.com/Dum2601/wpp-link-builder.git
   ```

2. Acesse o diretório do projeto

3. Instale as dependências:

   ```bash
   poetry install
   ```

### Executando a aplicação

Inicie o servidor de desenvolvimento:

```bash
poetry run uvicorn src.controller.main:app --reload
```

Abra o navegador e acesse:

```text
http://127.0.0.1:8000
```

### Como utilizar

1. Informe o número de telefone do destinatário.
<img width="1861" height="986" alt="image" src="https://github.com/user-attachments/assets/6c3fa0d9-df3d-443f-bc39-f9fcd73d0ab1" />
2. Digite a mensagem que deseja incluir no link.
<img width="1861" height="986" alt="image" src="https://github.com/user-attachments/assets/adbaa7fb-f8ae-4269-9a96-70be97d6966f" />
3. Clique em **Generate Link**.
<img width="1861" height="986" alt="image" src="https://github.com/user-attachments/assets/5b99e62d-4b28-42d8-a26f-16ebc38d0179" />
4. Copie o link gerado ou clique em **Open WhatsApp** para acessar a conversa.

**Formato do número de telefone**

Utilize o formato internacional, incluindo código do país e código de área, contendo somente números.

Exemplo:

```text
5571999999999
```

Não utilize espaços, parênteses, hífens ou o símbolo `+`.

### Estrutura do projeto

```text
link-para-numero-wpp/
├── src/
│   ├── controller/
│   │   └── main.py
│   ├── model/
│   │   ├── text_std.py
│   │   └── url_char.py
│   └── view/
│       ├── index.html
│       ├── style.css
│       └── utils/
│           └── reset.css
├── poetry.lock
├── pyproject.toml
└── README.md
```

### Observações

- A aplicação utiliza o formato oficial de links `wa.me` do WhatsApp.
- A geração do link não envia a mensagem automaticamente. O usuário precisa confirmar o envio pelo WhatsApp.
- O destinatário precisa possuir uma conta válida no WhatsApp.

---

## License

Check the repository for licensing information.
GNU General Public License v3.0 (GPL-3.0).
