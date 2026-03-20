# teste_kodland
# 🤖 Bot Telegram com Memória Simples (Aiogram)

Este projeto é um bot para o Telegram desenvolvido em Python utilizando a biblioteca **Aiogram**.
O objetivo é simular uma conversa interativa com o usuário, sem o uso de inteligência artificial externa.

---

## 📌 Funcionalidades

* Responde comandos básicos como `/start` e `/reset`
* Simula uma conversa com o usuário
* Armazena informações simples (como nome)
* Mantém um "estado" de conversa
* Responde de forma diferente dependendo do contexto

---

## 🧠 Como funciona

O bot utiliza um dicionário em memória para armazenar dados de cada usuário, como:

* ID do usuário
* Nome informado
* Estado atual da conversa

Com isso, ele consegue criar uma experiência mais dinâmica, por exemplo:

* Perguntar o nome
* Lembrar o nome depois
* Adaptar respostas com base no que foi dito

---

## ⚙️ Tecnologias utilizadas

* Python 3
* Aiogram (framework para bots do Telegram)

---

## 🚀 Como executar

1. Instale as dependências:

```
pip install aiogram==2.25.1
```

2. Crie um bot no Telegram usando o BotFather

3. Adicione seu token no código:

```
API_TOKEN = "SEU_TOKEN_AQUI"
```

4. Execute o bot:

```
python bot.py
```

---

## 💬 Exemplos de interação

* Usuário: oi

* Bot: Oi! Qual é seu nome?

* Usuário: João

* Bot: Prazer, João! Como você está?

* Usuário: tudo bem

* Bot: Estou ótimo 😄 E você?

---

## 🔄 Resetar conversa

Use o comando:

```
/reset
```

Para limpar a memória e reiniciar a interação.

---

## ⚠️ Limitações

* Não utiliza inteligência artificial real
* Funciona com base em regras pré-definidas
* A memória é temporária (reinicia ao parar o bot)

---

## 📌 Possíveis melhorias

* Adicionar banco de dados
* Criar botões interativos
* Expandir o número de respostas
* Implementar integração com APIs externas

---

## 👨‍💻 Autor

Projeto desenvolvido para aprendizado de bots com Python.
