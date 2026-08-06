from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, MessageHandler, filters, ConversationHandler, ContextTypes

TOKEN = "8854954378:AAE9YCbdEJmYkfpOzf8yUa9rNPW6RWtZCoM" #
ADMIN_ID = 8393419880 #

# States
SERVICE, GAME_SELECT, PACK_SELECT, GAME_ID, PAYMENT_METHOD, SLIP_UPLOAD = range(6)

GAMES = {
    'codm': {
        'name': 'Call Of Duty Mobile',
        'packs': {
            'cp80': '80 CP - Rs.350', 'cp400': '400 CP - Rs.1,650', 'cp800': '800 CP - Rs.3,200',
            'cp1600': '1,600 CP - Rs.6,200', 'cp2400': '2,400 CP - Rs.9,000', 'cp4000': '4,000 CP - Rs.14,500',
            'cp8800': '8,800 CP - Rs.31,000', 'battlepass': 'Battle Pass - Rs.1,900', 'bp_plus': 'Battle Pass + - Rs.3,800'
        }
    },
    'ff': {
        'name': 'Free Fire',
        'packs': {
            'd25': '25 Diamonds - Rs.90', 'd50': '50 Diamonds - Rs.170', 'd100': '100 Diamonds - Rs.320',
            'd310': '310 Diamonds - Rs.950', 'd520': '520 Diamonds - Rs.1,550', 'd1060': '1060 Diamonds - Rs.3,100',
            'd2180': '2180 Diamonds - Rs.6,200', 'weekly': 'Weekly Membership - Rs.750',
            'monthly': 'Monthly Membership - Rs.2,900', 'levelup': 'Level Up Pass - Rs.350'
        }
    }
}

PAYMENT_METHODS = {
    'bank': '🏦 Bank Transfer\nBank: Dialog Financial\nAccount Name: Pulindu Jayawardhana\nAccount Number: 001020428313',
    'ezcash': '📱 eZ Cash\nNumber 1: 076 7481880\nNumber 2: 076 0012610\nName: Pulindu Jayawardhana'
}

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("🎮 Mobile Games Topup", callback_data='service_games')],
        [InlineKeyboardButton("⚡ Fast VPN Servers", callback_data='service_vpn')],
        [InlineKeyboardButton("💻 PC Optimization", callback_data='service_pc')]
    ]
    await update.message.reply_text(
        "ආයුබෝවන්! 👋\n\nSima Topup Service වලට සාදරයෙන් පිළිගන්නවා\nමගෙන් ඔබට ලැබෙන Services:",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )
    return SERVICE

async def cancel(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Order එක Cancel කරා ❌\nආපහු පටන් ගන්න /start කරන්න")
    return ConversationHandler.END

async def service_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    service = query.data
    if service == 'service_games':
        keyboard = [
            [InlineKeyboardButton("Call Of Duty Mobile", callback_data='game_codm')],
            [InlineKeyboardButton("Free Fire", callback_data='game_ff')],
            [InlineKeyboardButton("⬅️ Back", callback_data='back_main')]
        ]
        await query.edit_message_text("🎮 Game එකක් තෝරන්න:", reply_markup=InlineKeyboardMarkup(keyboard))
        return GAME_SELECT
    elif service == 'service_vpn':
        await query.edit_message_text("⚡ Fast VPN Servers\n1 Month - Rs.800\n3 Month - Rs.2000\nContact Admin")
        return SERVICE
    elif service == 'service_pc':
        await query.edit_message_text("💻 PC Optimization Service\nRemote Support - Rs.1500\nContact Admin")
        return SERVICE

async def back_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    if query.data == 'back_main':
        keyboard = [
            [InlineKeyboardButton("🎮 Mobile Games Topup", callback_data='service_games')],
            [InlineKeyboardButton("⚡ Fast VPN Servers", callback_data='service_vpn')],
            [InlineKeyboardButton("💻 PC Optimization", callback_data='service_pc')]
        ]
        await query.edit_message_text("ආයුබෝවන්! 👋\n\nPulindu Topup Service වලට සාදරයෙන් පිළිගන්නවා", reply_markup=InlineKeyboardMarkup(keyboard))
        return SERVICE
    elif query.data == 'back_games':
        keyboard = [
            [InlineKeyboardButton("Call Of Duty Mobile", callback_data='game_codm')],
            [InlineKeyboardButton("Free Fire", callback_data='game_ff')],
            [InlineKeyboardButton("⬅️ Back", callback_data='back_main')]
        ]
        await query.edit_message_text("🎮 Game එකක් තෝරන්න:", reply_markup=InlineKeyboardMarkup(keyboard))
        return GAME_SELECT

async def game_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    game_key = query.data.split('_')[1]
    context.user_data['game'] = game_key
    packs = GAMES[game_key]['packs']
    keyboard = []
    pack_items = list(packs.items())
    for i in range(0, len(pack_items), 2):
        row = [InlineKeyboardButton(pack_items[i][1], callback_data=f'pack_{pack_items[i][0]}')]
        if i + 1 < len(pack_items):
            row.append(InlineKeyboardButton(pack_items[i+1][1], callback_data=f'pack_{pack_items[i+1][0]}'))
        keyboard.append(row)
    keyboard.append([InlineKeyboardButton("⬅️ Back", callback_data='back_games')])
    await query.edit_message_text(f"{GAMES[game_key]['name']} Packs:\n\nමිල ගනන් පහතින් තෝරන්න:", reply_markup=InlineKeyboardMarkup(keyboard))
    return PACK_SELECT

async def pack_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    context.user_data['pack'] = query.data.split('_')[1]
    await query.edit_message_text("ඔයාගේ Game ID එක මෙතන type කරන්න:\nCancel කරන්න /cancel")
    return GAME_ID

async def game_id_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data['game_id'] = update.message.text
    keyboard = [
        [InlineKeyboardButton("🏦 Bank Transfer", callback_data='pay_bank')],
        [InlineKeyboardButton("📱 eZ Cash", callback_data='pay_ezcash')]
    ]
    await update.message.reply_text("Payment Method එකක් තෝරන්න:", reply_markup=InlineKeyboardMarkup(keyboard))
    return PAYMENT_METHOD

async def payment_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    method = query.data.split('_')[1]
    context.user_data['payment'] = method
    details = PAYMENT_METHODS[method]
    await query.edit_message_text(
        f"{details}\n\n"
        f"සාරාංශය:\nGame: {GAMES[context.user_data['game']]['name']}\n"
        f"Pack: {GAMES[context.user_data['game']]['packs'][context.user_data['pack']]}\n"
        f"Game ID: {context.user_data['game_id']}\n\n"
        f"සල්ලි දාපු පස්සේ Payment Slip එකේ Photo එක දැන්ම එවන්න 📸"
    )
    return SLIP_UPLOAD

async def slip_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.message.photo:
        photo = update.message.photo[-1].file_id
        user_id = update.message.from_user.id
        caption = (
            f"🔔 නව Order එකක්!\n\n"
            f"User: @{update.message.from_user.username}\n"
            f"UserID: {user_id}\n" # Admin ට customer ට msg යවන්න ඕන නිසා
            f"Game: {GAMES[context.user_data['game']]['name']}\n"
            f"Pack: {GAMES[context.user_data['game']]['packs'][context.user_data['pack']]}\n"
            f"Game ID: {context.user_data['game_id']}\n"
            f"Payment: {context.user_data['payment']}"
        )
        keyboard = [[InlineKeyboardButton("✅ Topup Done", callback_data=f'done_{user_id}')]]
        await context.bot.send_photo(chat_id=ADMIN_ID, photo=photo, caption=caption, reply_markup=InlineKeyboardMarkup(keyboard))
        await update.message.reply_text("ඔයාගේ Slip එක ලැබුණා ✅\nTopup කරලා ඉවර උනාම අපි කියන්නම්. ස්තූතියි!")
        return ConversationHandler.END
    else:
        await update.message.reply_text("Photo එකක් විතරක් එවන්න 📸")
        return SLIP_UPLOAD

async def admin_done_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    if query.from_user.id!= ADMIN_ID: # Admin විතරක් click කරන්න පුලුවන්
        return
    user_id = int(query.data.split('_')[1])
    await context.bot.send_message(chat_id=user_id, text="🎉 ඔයාගේ Topup එක සාර්ථකයි!\nDiamonds/CP දැන් Game එකට ඇවිත් ඇති. ස්තූතියි Sima Topup Serves තෝරාගත්තට ❤️")
    await query.edit_message_caption(caption=query.message.caption + "\n\n✅ Completed", reply_markup=None)

def main():
    app = Application.builder().token(TOKEN).build()
    conv = ConversationHandler(
        entry_points=[CommandHandler("start", start)],
        states={
            SERVICE: [CallbackQueryHandler(service_handler)],
            GAME_SELECT: [CallbackQueryHandler(game_handler), CallbackQueryHandler(back_handler, pattern='^back_')],
            PACK_SELECT: [CallbackQueryHandler(pack_handler), CallbackQueryHandler(back_handler, pattern='^back_')],
            GAME_ID: [MessageHandler(filters.TEXT & ~filters.COMMAND, game_id_handler)],
            PAYMENT_METHOD: [CallbackQueryHandler(payment_handler)],
            SLIP_UPLOAD: [MessageHandler(filters.PHOTO, slip_handler)],
        },
        fallbacks=[CommandHandler("cancel", cancel)] # <-- Cancel command එක
    )
    app.add_handler(conv)
    app.add_handler(CallbackQueryHandler(admin_done_handler, pattern='^done_')) # <-- Admin Done button
    print("Bot is running...")
    app.run_polling()

if __name__ == "__main__":
    main()