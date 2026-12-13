import os
import telebot
from telebot import types

BOT_TOKEN = "9089301971:AAFnEuWuqJMggCmLUwVxBVRRdrh6pEDyr1A"
BANK_ACCOUNT_ID = "4b48bf4a74f2f7ff1f9a17a031899d39"
BARCODE_FILE = "bank_account.jpg"
bot = telebot.TeleBot(BOT_TOKEN, parse_mode="Markdown")

user_orders = {}

CATEGORIES = {
    "games": {
        "title": "شحن الألعاب 🎮",
        "prompt": "أرسل **ID** بشكل صحيح:",
        "items": {
            "pubg": {"name": "ببجي موبايل (PUBG)", "price": 1.0},
            "freefire": {"name": "فري فاير (Free Fire)", "price": 1.0},
            "jawaker": {"name": "جواكر (Jawaker)", "price": 1.0},
            "codm": {"name": "كول أوف ديوتي (CODM)", "price": 1.0},
            "roblox": {"name": "روبلوكس (Roblox)", "price": 1.0},
            "mlbb": {"name": "موبايل ليجندز (MLBB)", "price": 1.0},
            "efootball": {"name": "إي فوتبول (eFootball)", "price": 1.0},
        },
    },
    "likes_followers": {
        "title": "لايكات ومتابعين 📱",
        "prompt": "أرسل **الرابط الصحيح** للطلب:",
        "items": {
            "ig_followers_30k": {"name": "متابعين انستغرام (30k حقيقي)", "price": 30.0},
            "ig_followers_100k": {"name": "متابعين انستغرام (100k حقيقي)", "price": 80.0},
            "yt_subs_10k": {"name": "مشتركين يوتيوب (10k حقيقي)", "price": 11.0},
            "yt_subs_20k": {"name": "مشتركين يوتيوب (20k حقيقي)", "price": 18.0},
            "ig_likes_10k": {"name": "لايكات انستغرام (10,000 لايك)", "price": 10.0},
            "ig_likes_50k": {"name": "لايكات انستغرام (50,000 لايك)", "price": 45.0},
            "yt_likes_10k": {"name": "لايكات يوتيوب (10k)", "price": 10.0},
            "yt_likes_20k": {"name": "لايكات يوتيوب (20k)", "price": 18.0},
        },
    },
    "icloud_accounts": {
        "title": "حسابات آيكلاود 🍏",
        "prompt": "أرسل **بيانات الاستلام أو التواصل** المطلوبة لحساب الآيكلاود:",
        "items": {
            "icloud_account": {"name": "حساب آيكلاود", "price": 5.0},
        },
    },
    "virtual_numbers": {
        "title": "أرقام وهمية 📞",
        "prompt": "أرسل **بيانات التواصل أو الاستلام** المطلوبة للرقم:",
        "items": {
            "us_virtual_number": {"name": "رقم أمريكي وهمي (ضمان شهر)", "price": 2.0},
        },
    },
    "dating_apps": {
        "title": "تطبيقات التعارف 💬",
        "prompt": "أرسل **البريد الإلكتروني أو اسم المستخدم/الحساب** المطلوب تفعيل أو شحن الخدمة عليه:",
        "items": {
            "tinder_plus": {"name": "Tinder Plus — شهر", "price": 4},
            "tinder_gold": {"name": "Tinder Gold — شهر", "price": 7},
            "tinder_platinum": {"name": "Tinder Platinum — شهر", "price": 10},
            "bumble_boost": {"name": "Bumble Boost — شهر", "price": 5},
            "bumble_premium": {"name": "Bumble Premium — شهر", "price": 9},
            "hinge_plus": {"name": "Hinge+ — شهر", "price": 6},
            "hinge_x": {"name": "HingeX — شهر", "price": 11},
            "badoo_premium": {"name": "Badoo Premium — شهر", "price": 4},
            "okcupid_basic": {"name": "OkCupid Basic — شهر", "price": 5},
            "muzz_gold": {"name": "Muzz Gold — شهر", "price": 7},
            "boosts_5": {"name": "تعزيز ظهور / Boosts (5 مرات)", "price": 6},
            "dating_vip": {"name": "باقة VIP شاملة — شهر", "price": 15},
        },
    },
}

def main_menu_keyboard():
    markup = types.InlineKeyboardMarkup(row_width=1)
    for cat_key, cat_data in CATEGORIES.items():
        count = len(cat_data["items"])
        btn_text = f"{cat_data['title']} ({count})"
        markup.add(types.InlineKeyboardButton(text=btn_text, callback_data=f"cat:{cat_key}"))
    return markup


@bot.message_handler(commands=["start"])
def send_welcome(message):
    user_orders.pop(message.from_user.id, None)
    bot.send_message(
        message.chat.id,
        "أهلاً بك في بوت هيتمان سوريا 👋\nاختر القسم المطلوب:",
        reply_markup=main_menu_keyboard(),
    )


@bot.callback_query_handler(func=lambda call: call.data.startswith("cat:"))
def handle_category(call):
    cat_key = call.data.split(":", 1)[1]
    cat_data = CATEGORIES.get(cat_key)
    if not cat_data:
        bot.answer_callback_query(call.id, "القسم غير متوفر")
        return

    markup = types.InlineKeyboardMarkup(row_width=1)
    for item_key, item_data in cat_data["items"].items():
        label = f"{item_data['name']} - {item_data['price']}$"
        markup.add(
            types.InlineKeyboardButton(
                text=label, callback_data=f"item:{cat_key}:{item_key}"
            )
        )
    markup.add(types.InlineKeyboardButton(text="⬅️ رجوع للأقسام", callback_data="back_main"))

    bot.edit_message_text(
        chat_id=call.message.chat.id,
        message_id=call.message.message_id,
        text=f"*{cat_data['title']}*\nاختر الباقة المطلوبة:",
        reply_markup=markup,
    )


@bot.callback_query_handler(func=lambda call: call.data == "back_main")
def handle_back_main(call):
    user_orders.pop(call.from_user.id, None)
    bot.edit_message_text(
        chat_id=call.message.chat.id,
        message_id=call.message.message_id,
        text="أهلاً بك في بوت هيتمان سوريا 👋\nاختر القسم المطلوب:",
        reply_markup=main_menu_keyboard(),
    )


@bot.callback_query_handler(func=lambda call: call.data.startswith("item:"))
def handle_item_selection(call):
    _, cat_key, item_key = call.data.split(":", 2)
    cat_data = CATEGORIES.get(cat_key)
    item_data = cat_data["items"].get(item_key) if cat_data else None

    if not item_data:
        bot.answer_callback_query(call.id, "الخدمة غير متوفرة")
        return

    user_orders[call.from_user.id] = {
        "cat_key": cat_key,
        "item_name": item_data["name"],
        "price": item_data["price"],
        "details": None,
    }

    bot.send_message(
        call.message.chat.id,
        f"لقد اخترت: *{item_data['name']}*\nالسعر: *{item_data['price']}$*\n\n{cat_data['prompt']}",
    )


@bot.message_handler(func=lambda message: message.from_user.id in user_orders)
def receive_order_details(message):
    order = user_orders[message.from_user.id]
    order["details"] = (message.text or "").strip()

    summary = (
        "✅ ملخص طلبك:\n"
        f"• الخدمة: {order['item_name']}\n"
        f"• السعر: {order['price']}$\n"
        f"• البيانات/الرابط: {order['details']}\n\n"
        f"لإتمام الدفع، حوّل المبلغ إلى حساب الشام كاش👈🏻:\n{BANK_ACCOUNT_ID}\n"
        "ثم أرسل إشعار التحويل وسنرد عليك خلال دقائق."
    )
    user_orders.pop(message.from_user.id, None)

    base_dir = os.path.dirname(os.path.abspath(__file__))
    photo_path = os.path.join(base_dir, BARCODE_FILE)

    if not os.path.exists(photo_path):
        bot.send_message(
            message.chat.id,
            summary + f"\n\n(لم أجد ملف الصورة في المسار: {photo_path})",
            parse_mode=None,
            reply_markup=main_menu_keyboard(),
        )
        return

    try:
        with open(photo_path, "rb") as photo:
            bot.send_photo(
                message.chat.id,
                photo,
                caption=summary,
                parse_mode=None,
                reply_markup=main_menu_keyboard(),
            )
    except Exception as e:
        bot.send_message(
            message.chat.id,
            summary + f"\n\n(تعذر إرسال الصورة: {e})",
            parse_mode=None,
            reply_markup=main_menu_keyboard(),
        )


if __name__ == "__main__":
    print("Bot is running...")
    bot.infinity_polling(skip_pending=True)