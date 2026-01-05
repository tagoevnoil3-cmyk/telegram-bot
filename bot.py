import telebot
TOKEN = "8057069793:AAGUfWr8OVPZKOCPX34JvMUk9eaBTf5jXHg"
bot = telebot.TeleBot(TOKEN)
@bot.message_handler(commands=['start'])
def main(message):
	bot.send_message(message.chat.id, "Hello world")  
	@bot.message_handler(content_types=['text']) 
	def echo(message): 
		bot.reply_to(message,"Я получил:"+message.text)
print("Бот запушен...:")  
bot.polling(none_stop=True)
