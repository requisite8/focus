import telebot
import json
import os

TOKEN = os.getenv('7953331551:AAF1Ebhy29HuRiKUMO-nf3Olwd_n6_5z8Iw') 
bot = telebot.TeleBot(TOKEN)
DATA_FILE = 'plans.json'


if os.path.exists(DATA_FILE):
    with open(DATA_FILE, 'r', encoding='utf-8') as f:
        plan = json.load(f)
        # ключи из json приходят как строки -> переводим в int
        plan = {int(k): v for k, v in plan.items()}
else:
    plan = {}


def save_plans():
    # json не умеет в ключи-числа, поэтому переводим их в строки
    data_to_save = {str(k): v for k, v in plan.items()}
    with open(DATA_FILE, 'w', encoding='utf-8') as f:
        json.dump(data_to_save, f, ensure_ascii=False, indent=2)

@bot.message_handler(commands=['start'])
def start(msg):
    bot.send_message(msg.chat.id,"Здравствуйте сир.")
    bot.send_message(msg.chat.id,"Что соизволите делать?\n Подкорректировать план - /plan \n Показать план - /show \n ибо предпочтете что-то другое? \n в таком случае прошу ввести /gg ")

#@bot.message_handler(commands=['My_plan'])
#def day_plan(msg):
#   
#    bot.send_message(mgs.chat.id, "")
    

@bot.message_handler(commands=['plan'])
def handler_plan(msg):
    bot.send_message(msg.chat.id,'Сир, прошу внесите запланированные дела.')
    bot.register_next_step_handler(msg, save_info)

def save_info(msg):
    user_id = msg.chat.id
    text = msg.text

    if user_id not in plan:
        plan[user_id] = []

    plan[user_id].append(text)
    save_plans()
    bot.send_message(user_id, 'Ваш план теперь записан✔')

@bot.message_handler(commands=['show'])
def show_plan(msg):
    user_id = msg.chat.id
    
    if user_id not in plan or len(plan[user_id]) == 0:
        bot.send_message(user_id, 'Ваша светлость, планов нет, если есть желание внести план -> введите команду /plan')
        return
    user_record = plan[user_id]
    text = "Месье, ваши записи: \n"
    number = 1
    for record in user_record:
        text += f"{number}. {record} \n"
        number += 1
    bot.send_message(user_id, text)


@bot.message_handler(commands=['delete'])
def delete_plan(msg):
    user_id = msg.chat.id

    if user_id not in plan:
        bot.send_message(user_id, 'У вас нет записей для удаления, сир.')
        return
    bot.send_message(user_id, 'Ваша светлость, укажите номер записи, которую желаете удалить.')
    bot.register_next_step_handler(msg, delete_step)

def delete_step(msg):
    user_id = msg.chat.id

    index = int(msg.text)
    if index <= 0 or index > 100:
        bot.send_message(user_id, "Такой записи нет, сир. Введите команду /show чтобы посмотреть номера.")
        return
        
    deleted = plan[user_id].pop(index -1)
    save_plans()

    bot.send_message(user_id, f'Запись удалена: “{deleted}” ✔')
bot.polling(none_stop=True)