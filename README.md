# Chatbot AI

Chatbot web feito com Streamlit e a API do Google Gemini, com histórico de conversa na sessão e layout de chat personalizado.

## Tecnologias

- Python
- Streamlit
- Google Gen AI (`google-genai`)
- Modelo configurado no código: `gemini-3.8-flash`

## Como rodar localmente

1. Clone o repositório e entre na pasta:

   ```bash
   git clone https://github.com/freddmagalhaes/chatbot-ai.git
   cd chatbot-ai
   ```

2. Crie e ative um ambiente virtual:

   ```bash
   python -m venv venv
   source venv/bin/activate  # Windows: venv\Scripts\activate
   ```

3. Instale as dependências:

   ```bash
   pip install -r requirements.txt
   ```

4. Configure a chave da API do Google nos secrets do Streamlit. Crie o arquivo `.streamlit/secrets.toml`:

   ```toml
   GOOGLE_API_KEY = "sua-chave-aqui"
   ```

   Nunca commite esse arquivo com a chave real. Há um exemplo em `.streamlit/secrets.toml.example`.

5. Rode a aplicação:

   ```bash
   streamlit run main.py
   ```

6. Acesse no navegador o endereço exibido no terminal (por padrão, `http://localhost:8501/`).

## Estrutura

- `main.py` — aplicação Streamlit e integração com o Gemini
- `chat_layout.py` — layout/estilo do chat
- `requirements.txt` — dependências do projeto

## Testes

```bash
pip install pytest ruff
python -m pytest
ruff check .
```

## Segurança

- O arquivo real `.streamlit/secrets.toml` está no `.gitignore` e nunca deve ser commitado.
- Mensagens do usuário são escapadas antes de ir para o HTML do chat.
- Entradas acima de 4.000 caracteres são recusadas para controlar custo e abuso da API.
