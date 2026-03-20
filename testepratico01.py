from aiogram import Bot, Dispatcher, types
from aiogram.utils import executor


# 🔑 Coloque seu token aqui
API_TOKEN = "8314542687:AAEVEIYZi4m30A--FC4zE67DWvOI7vpOeq0"
bot = Bot(token=API_TOKEN)
dp = Dispatcher(bot)



# memória simples
usuarios = {}

@dp.message_handler(commands=["start"])
async def start(message: types.Message):
    usuarios[message.from_user.id] = {"estado": None}
    await message.reply("Olá! Qual é seu nome?")

@dp.message_handler(commands=["reset"])
async def reset(message: types.Message):
    usuarios[message.from_user.id] = {"estado": None}
    await message.reply("Conversa reiniciada 🔄")

@dp.message_handler()
async def chat(message: types.Message):
    user_id = message.from_user.id
    texto = message.text.lower()

    if user_id not in usuarios:
        usuarios[user_id] = {"estado": None}

    estado = usuarios[user_id]["estado"]

    # 🟡 fluxo de conversa
    if estado == "esperando_nome":
        usuarios[user_id]["nome"] = texto
        usuarios[user_id]["estado"] = None
        await message.reply(f"Prazer, {texto}! Como você está?")
    
    elif "oi" in texto or "olá" in texto:
        usuarios[user_id]["estado"] = "esperando_nome"
        await message.reply("Oi! Qual é seu nome?")
    
    elif "estou bem" in texto:
        await message.reply("Estou ótimo 😄 E você?")
    
    elif "meu nome é" in texto:
        nome = texto.replace("meu nome é", "").strip()
        usuarios[user_id]["nome"] = nome
        await message.reply(f"Legal, {nome}!")
    
    elif "como você se chama" in texto:
        await message.reply("Sou um bot simples 🤖")
    
    elif "tchau" in texto:
        await message.reply("Tchau! Até mais 👋")
    
    else:
        # resposta padrão com memória
        nome = usuarios[user_id].get("nome", "amigo")
        await message.reply(f"Não entendi muito bem, {nome} 🤔")

if __name__ == "__main__":
    executor.start_polling(dp, skip_updates=True)