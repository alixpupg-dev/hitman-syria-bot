import os
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    CallbackQueryHandler,
    MessageHandler,
    ContextTypes,
    filters,
)

# ==========================================
# 1. ضع التوكن الجديد ورقمك الإداري هنا
# ==========================================
BOT_TOKEN = os.getenv("BOT_TOKEN", "9089301971:AAFnEuWuqJMggCmLUwVxBVRRdrh6pEDyr1A")
ADMIN_CHAT_ID = int(os.getenv("ADMIN_CHAT_ID", "6177868528"))
BANK_IMAGE_PATH = "bank_account.jpg"
BANK_ACCOUNT_ID = "4b48bf4a74f2f7ff1f9a17a031899d39"

# ==========================================
# 2. قائمة الخدمات والباقات والأسعار بالدولار ($)
# ==========================================
CATEGORIES = {
    "games": {
        "title": "🎮 شحن الألعاب",
        "prompt": "أرسل **ID اللاعب** بشكل صحيح:",
        "items": {
            "pubg": ("ببجي موبايل (PUBG)", [("60 UC", "1.20$"), ("325 UC", "5.50$"), ("660 UC", "10.80$")]),
            "freefire": ("فري فاير (Free Fire)", [("100 جوهرة", "1.15$"), ("310 جوهرة", "3.20$"), ("520 جوهرة", "5.20$")]),
            "jawaker": ("جواكر (Jawaker)", [("باقة صغيرة", "2.00$"), ("باقة متوسطة", "5.00$"), ("باقة كبيرة", "10.00$")]),
            "codm": ("كول أوف ديوتي (COD Mobile)", [("80 CP", "1.25$"), ("420 CP", "5.50$"), ("880 CP", "11.00$")]),
            "roblox": ("روبلوكس (Roblox)", [("400 Robux", "5.50$"), ("800 Robux", "10.50$"), ("1700 Robux", "21.00$")]),
            "mlbb": ("موبايل ليجندز (Mobile Legends)", [("86 ماسة", "1.60$"), ("172 ماسة", "3.10$"), ("257 ماسة", "4.60$")]),
            "efootball": ("إي فوتبول (eFootball)", [("130 كوينز", "1.30$"), ("300 كوينز", "2.90$"), ("1040 كوينز", "9.50$")]),
            "fortnite": ("فورتنايت (Fortnite)", [("1000 V-Bucks", "8.50$"), ("2800 V-Bucks", "21.50$")]),
            "apex": ("أبيكس ليجندز (Apex)", [("باقة شحن 1", "3.00$"), ("باقة شحن 2", "7.50$")]),
            "coc": ("كلاش أوف كلانس (Clash of Clans)", [("80 جوهرة", "1.30$"), ("500 جوهرة", "5.50$"), ("1200 جوهرة", "10.50$")]),
            "cr": ("كلاش رويال (Clash Royale)", [("80 جوهرة", "1.30$"), ("500 جوهرة", "5.50$")]),
            "8ball": ("8 بول بول (8 Ball Pool)", [("باقة كوينز 1", "2.00$"), ("باقة كوينز 2", "5.00$")]),
        },
    },
    "streaming": {
        "title": "🎬 اشتراكات وبرامج",
        "prompt": "أرسل **البريد الإلكتروني أو اسم الحساب** المطلوب اشتراكه:",
        "items": {
            "netflix": ("نتفلكس (Netflix)", [("اشتراك شهر", "3.50$"), ("اشتراك 3 أشهر", "9.50$")]),
            "shahid": ("شاهد (Shahid VIP)", [("اشتراك شهر", "3.00$"), ("اشتراك 3 أشهر", "8.00$")]),
            "spotify": ("سبوتيفاي (Spotify)", [("اشتراك شهر", "2.50$"), ("اشتراك 3 أشهر", "6.50$")]),
            "youtube": ("يوتيوب بريميوم (YouTube)", [("اشتراك شهر", "2.50$"), ("عائلي شهر", "4.50$")]),
            "disney": ("ديزني بلس (Disney+)", [("اشتراك شهر", "3.00$")]),
            "prime": ("أمازون برايم (Prime Video)", [("اشتراك شهر", "2.50$")]),
            "canva": ("كانفا برو (Canva Pro)", [("اشتراك شهر", "1.50$"), ("اشتراك سنة", "8.00$")]),
            "chatgpt": ("شات جي بي تي بلس (ChatGPT Plus)", [("اشتراك شهر", "18.00$")]),
        },
    },
    "social": {
        "title": "⭐ تيليغرام ومنصات",
        "prompt": "أرسل **اسم المستخدم (@username)** أو **رابط الحساب/القناة**:",
        "items": {
            "tg_stars": ("نجوم تيليغرام (Telegram Stars)", [("50 نجمة", "1.10$"), ("100 نجمة", "2.10$"), ("250 نجمة", "5.00$"), ("500 نجمة", "9.80$")]),
            "tg_premium": ("تيليغرام بريميوم (Telegram Premium)", [("3 أشهر", "13.00$"), ("6 أشهر", "18.00$"), ("سنة", "32.00$")]),
            "tg_boost": ("تعزيز قنوات تيليغرام (Boosts)", [("5 تعزيزات", "4.00$"), ("10 تعزيزات", "7.50$")]),
            "tiktok": ("تيك توك (TikTok Coins)", [("70 عملة", "1.20$"), ("350 عملة", "5.50$"), ("700 عملة", "11.00$")]),
            "snapchat": ("سناب شات (Snapchat+)", [("اشتراك شهر", "3.50$"), ("اشتراك سنة", "28.00$")]),
            "discord": ("ديسكورد نيترو (Discord Nitro)", [("اشتراك شهر", "4.50$"), ("اشتراك سنة", "42.00$")]),
        },
    },
    "dating": {
        "title": "💬 تطبيقات تعارف ودردشة",
        "prompt": "أرسل **ID أو رقم الحساب أو البريد** المرتبط بالتطبيق:",
        "items": {
            "tinder": ("تيندر (Tinder)", [("اشتراك شهر", "6.00$"), ("3 أشهر", "15.00$")]),
            "bumble": ("بامبل (Bumble)", [("اشتراك شهر", "6.00$")]),
            "azar": ("أزور (Azar)", [("باقة جواهر 1", "3.00$"), ("باقة جواهر 2", "7.50$")]),
            "bigo": ("بيغو لايف (Bigo Live)", [("100 ألماس", "2.30$"), ("250 ألماس", "5.50$")]),
            "likee": ("لايكي (Likee)", [("باقة ألماس 1", "2.50$"), ("باقة ألماس 2", "6.00$")]),
            "tango": ("تانغو (Tango)", [("باقة عملات 1", "3.00$"), ("باقة عملات 2", "7.00$")]),
            "hala": ("هلا (Hala)", [("باقة شحن 1", "2.50$"), ("باقة شحن 2", "5.50$")]),
            "yalla": ("يلا (Yalla)", [("باقة ألماس 1", "2.50$"), ("باقة ألماس 2", "6.00$")]),
            "metch": ("ميتش / ووكي (Metch / Wakie)", [("باقة شحن", "3.50$")]),
        },
    },
    "boost": {
        "title": "رشق متابعين ولايكات 🚀",
        "prompt": "أرسل **رابط الحساب أو المنشور أو اسم المستخدم (@username)** المطلوب:",
        "items": {
            "ig_followers": ("متابعين انستغرام (Instagram Followers)", [
                ("30k متابع حقيقي", "30.00$"),
                ("100k متابع حقيقي", "80.00$"),
            ]),
            "yt_subs": ("مشتركين يوتيوب (YouTube Subscribers)", [
                ("10k حقيقي", "11.00$"),
                ("20k حقيقي", "18.00$"),
            ]),
            "ig_likes": ("لايكات انستغرام (Instagram Likes)", [
                ("10,000 لايك", "10.00$"),
                ("50,000 لايك", "45.00$"),
            ]),
            "yt_likes": ("لايكات يوتيوب (YouTube Likes)", [
                ("باقة لايكات يوتيوب", "حدد السعر"),
            ]),
        },
    },
    "services": {
        "title": "خدمات وحسابات رقمية 📱",
        "prompt": "أرسل **البريد الإلكتروني أو اسم المستخدم أو وسيلة التواصل** المطلوبة للخدمة:",
        "items": {
            "icloud_acc": ("حساب آيكلاود (iCloud Account)", [
                ("حساب آيكلاود", "5.00$"),
            ]),
            "us_number": ("رقم أمريكي وهمي (US Virtual Number)", [
                ("رقم أمريكي — ضمان شهر", "2.00$"),
            ]),
        },
    },
    "boost": {
        "title": "رشق متابعين ولايكات 🚀",
        "prompt": "أرسل **رابط الحساب أو المنشور أو اسم المستخدم (@username)** المطلوب:",
        "items": {
            "ig_followers": ("متابعين انستغرام (Instagram Followers)", [
                ("30k متابع حقيقي", "30.00$"),
                ("100k متابع حقيقي", "80.00$"),
            ]),
            "yt_subs": ("مشتركين يوتيوب (YouTube Subscribers)", [
                ("10k حقيقي", "11.00$"),
                ("20k حقيقي", "18.00$"),
            ]),
            "ig_likes": ("لايكات انستغرام (Instagram Likes)", [
                ("10,000 لايك", "10.00$"),
                ("50,000 لايك", "45.00$"),
            ]),
            "yt_likes": ("لايكات يوتيوب (YouTube Likes)", [
                ("باقة لايكات يوتيوب", "حدد السعر"),
            ]),
        },
    },

    "services": {
        "title": "خدمات وحسابات رقمية 📱",
        "prompt": "أرسل **البريد الإلكتروني أو اسم المستخدم أو وسيلة التواصل** المطلوبة للخدمة:",
        "items": {
            "icloud_acc": ("حساب آيكلاود (iCloud Account)", [
                ("حساب آيكلاود", "5.00$"),
            ]),
            "us_number": ("رقم أمريكي وهمي (US Virtual Number)", [
                ("رقم أمريكي — ضمان شهر", "2.00$"),
            ]),
        },
    },
}  # <-- هذا القوس هو نهاية قاموس CATEGORIES بالكامل


def home_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("🎮 شحن الألعاب (12)", callback_data="cat_games")],
        [InlineKeyboardButton("🎬 اشتراكات وبرامج (8)", callback_data="cat_streaming")],
        [InlineKeyboardButton("⭐ تيليغرام ومنصات (6)", callback_data="cat_social")],
        [InlineKeyboardButton("💬 تطبيقات تعارف ودردشة (9)", callback_data="cat_dating")],
    ])


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    context.user_data.clear()
    await update.message.reply_text(
        "أهلاً بك في بوت **هيتمان سوريا** 👋\nاختر القسم المطلوب:",
        reply_markup=home_keyboard(),
        parse_mode="Markdown",
    )


async def buttons(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    query = update.callback_query
    await query.answer()
    data = query.data

    if data == "home":
        context.user_data.clear()
        await query.edit_message_text("اختر القسم المطلوب:", reply_markup=home_keyboard())

    elif data.startswith("cat_"):
        cat_key = data.replace("cat_", "")
        cat = CATEGORIES[cat_key]
        context.user_data["cat_key"] = cat_key
        context.user_data["cat_title"] = cat["title"]

        rows = []
        btns = []
        for app_key, (app_name, _) in cat["items"].items():
            btns.append(InlineKeyboardButton(app_name, callback_data=f"app_{cat_key}_{app_key}"))
            if len(btns) == 2:
                rows.append(btns)
                btns = []
        if btns:
            rows.append(btns)
        rows.append([InlineKeyboardButton("⬅️ رجوع للأقسام", callback_data="home")])

        await query.edit_message_text(
            f"اختر التطبيق أو اللعبة من **{cat['title']}**:",
            reply_markup=InlineKeyboardMarkup(rows),
            parse_mode="Markdown",
        )

    elif data.startswith("app_"):
        _, cat_key, app_key = data.split("_", 2)
        app_name, packages = CATEGORIES[cat_key]["items"][app_key]
        context.user_data["app_key"] = app_key
        context.user_data["app_name"] = app_name

        rows = [
            [InlineKeyboardButton(f"{pkg} — {price}", callback_data=f"pkg_{cat_key}_{app_key}_{i}")]
            for i, (pkg, price) in enumerate(packages)
        ]
        rows.append([InlineKeyboardButton("⬅️ رجوع للقائمة", callback_data=f"cat_{cat_key}")])

        await query.edit_message_text(
            f"**{app_name}**\nاختر الباقة المناسبة:",
            reply_markup=InlineKeyboardMarkup(rows),
            parse_mode="Markdown",
        )

    elif data.startswith("pkg_"):
        _, cat_key, app_key, idx_str = data.split("_", 3)
        items = CATEGORIES.get(cat_key, {}).get("items", {})
if app_key not in items:
    await query.answer("هذا الخيار غير متوفر حالياً", show_alert=True)
    return
app_name, packages = items[app_key]
        pkg_name, price = packages[int(idx_str)]

        context.user_data["package"] = pkg_name
        context.user_data["price"] = price
        context.user_data["step"] = "waiting_account"

        await query.edit_message_text(
            f"✅ الخدمة: **{app_name}**\n"
            f"📦 الباقة: **{pkg_name}**\n"
            f"💰 السعر: **{price}**\n\n"
            f"{CATEGORIES[cat_key]['prompt']}",
            parse_mode="Markdown",
        )

    elif data == "pay_bank":
        context.user_data["step"] = "waiting_receipt"
        caption = (
            f"🏦 **معلومات الدفع البنكي**\n"
            f"• الخدمة: {context.user_data.get('app_name')}\n"
            f"• الباقة: {context.user_data.get('package')}\n"
            f"• المبلغ: **{context.user_data.get('price')}**\n"
            f"• الحساب: `{context.user_data.get('account')}`\n\n"
            "حوّل المبلغ إلى الحساب الموضح في الصورة، ثم أرسل **صورة إشعار التحويل** هنا."
        )
        if os.path.exists(BANK_IMAGE_PATH):
            with open(BANK_IMAGE_PATH, "rb") as photo:
                await query.message.reply_photo(photo=photo, caption=caption, parse_mode="Markdown")
        else:
            await query.message.reply_text(
                caption + "\n\n*(ارفع صورة الحساب البنكي باسم bank_account.jpg داخل المشروع)*",
                parse_mode="Markdown",
            )


async def text_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if context.user_data.get("step") == "waiting_account":
        context.user_data["account"] = update.message.text.strip()
        context.user_data["step"] = "waiting_pay"

        kb = InlineKeyboardMarkup([
            [InlineKeyboardButton("🏦 دفع عبر الحساب البنكي", callback_data="pay_bank")],
            [InlineKeyboardButton("🔄 بدء طلب جديد", callback_data="home")],
        ])
        await update.message.reply_text(
            f"تم حفظ البيانات: `{context.user_data['account']}`\n"
            f"المبلغ المطلوب: **{context.user_data['price']}**\n\n"
            "اضغط على زر الدفع لعرض صورة الحساب البنكي:",
            reply_markup=kb,
            parse_mode="Markdown",
        )
    else:
        await update.message.reply_text("أرسل /start لفتح قائمة الخدمات.")


async def photo_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if context.user_data.get("step") == "waiting_receipt":
        file_id = update.message.photo[-1].file_id
        user = update.effective_user

        msg = (
            "📥 **طلب شحن جديد**\n"
            f"👤 العميل: {user.full_name} (@{user.username or 'بدون_معرف'})\n"
            f"🆔 ID العميل: `{user.id}`\n"
            f"🎮 الخدمة: {context.user_data.get('app_name')}\n"
            f"📦 الباقة: {context.user_data.get('package')}\n"
            f"💰 السعر: {context.user_data.get('price')}\n"
            f"🔑 الحساب: `{context.user_data.get('account')}`"
        )
        await context.bot.send_photo(
            chat_id=ADMIN_CHAT_ID,
            photo=file_id,
            caption=msg,
            parse_mode="Markdown",
        )
        context.user_data.clear()
        await update.message.reply_text(
            "✅ تم استلام إشعار التحويل، سيتم تنفيذ الشحن بعد التحقق من الدفع."
        )
    else:
        await update.message.reply_text("اختر الخدمة والباقة أولاً عبر /start.")


def main() -> None:
    if not BOT_TOKEN or BOT_TOKEN == "ضع_التوكن_الجديد_هنا":
        raise RuntimeError("يرجى وضع التوكن الجديد في BOT_TOKEN قبل التشغيل.")
    app = ApplicationBuilder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(buttons))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, text_handler))
    app.add_handler(MessageHandler(filters.PHOTO, photo_handler))
    print("Bot is running...")
    app.run_polling(drop_pending_updates=True)


if __name__ == "__main__":
    main()
