import telebot
from openai import OpenAI

# Tokenlar
TELEGRAM_TOKEN = "************************************************"
OPENAI_API_KEY = "***********************************************"

bot = telebot.TeleBot(TELEGRAM_TOKEN)
client = OpenAI(api_key=OPENAI_API_KEY)


@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(
        message.chat.id,
        "Salom \nMendan xarqanday savolingizni so'rang!\nJavob beraman :)\n"
        "Agar bo'tda qandaydur muammo bo'lsa admin: @taeju_07 ga murojaat qiling.."
    )


@bot.message_handler(content_types=['text'])
def ai_chat(message):
    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "You are a helpful assistant. Answer in Uzbek."},
                {"role": "user", "content": message.text}
            ]
        )

        answer = response.choices[0].message.content
        bot.send_message(message.chat.id, answer)

    except Exception as e:
        bot.send_message(message.chat.id, f"Xatolik yuz berdi ❌\n{e}")


bot.infinity_polling()