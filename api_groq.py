import requests

# ==================================================
# Script: api_groq.py
# Autor: Michel Lewin
# Objetivo: Interagir com a API do Groq pelo terminal
# ==================================================

# Sua API Key do Groq (⚠️ manter em segredo se compartilhar o código)
API_KEY = "SUA API KEY"

# Endpoint oficial do Groq para chat
API_URL = "https://api.groq.com/openai/v1/chat/completions"

# Modelo (você pode trocar por outro suportado pelo Groq)
MODEL = "llama-3.1-8b-instant"

def send_prompt(prompt: str) -> str:
    """
    Envia um prompt para a API do Groq e retorna a resposta.
    """
    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": MODEL,
        "messages": [{"role": "user", "content": prompt}],
        "temperature": 0.7
    }

    response = requests.post(API_URL, headers=headers, json=payload)
    response.raise_for_status()  # Lança erro caso a requisição falhe
    data = response.json()

    return data["choices"][0]["message"]["content"].strip()


def main():
    print("🚀 Chat com Groq iniciado! Digite 'exit' para sair.\n")

    while True:
        user_input = input("Você: ")
        if user_input.lower() in {"exit", "sair", "quit"}:
            print("👋 Encerrando o chat. Até mais!")
            break

        try:
            answer = send_prompt(user_input)
            print(f"\n🤖 Groq: {answer}\n")
        except Exception as e:
            print(f"❌ Erro: {e}\n")


if __name__ == "__main__":
    main()
