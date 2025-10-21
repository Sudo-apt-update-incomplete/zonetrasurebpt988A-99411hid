import asyncio
from aiogram import Bot, Dispatcher, types, F
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.filters import Command
from aiogram.utils.keyboard import InlineKeyboardBuilder

# --- Bot Token ---
BOT_TOKEN = "8412806860:AAGqLy7EpZ_TxzpKhWonRKI2QFvReeVJEw0"
bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

# --- Allowed user IDs ---
ALLOWED_USERS = {7581284101}  # Replace with your Telegram user ID(s)

def is_authorized(user_id: int) -> bool:
    return user_id in ALLOWED_USERS

# --- Source Channel ID ---
SOURCE_CHANNEL_ID = -1003199304285  # Replace with your private channel ID

# --- Vendors list ---
VENDORS = [
    "TCM_Academy", "INE", "EC_Council", "Offsec", "Sector7",
    "Pentester_Academy", "HTB_Academy", "SpecterOps",
    "Altered_Security", "Maltrak", "Cybr", "TrainSec"
]

# --- Sub-buttons for each vendor with placeholder message IDs ---
VENDOR_SUBBUTTONS = {
    "TCM_Academy": {"Practical Ethical Hacking": [288,289,290], "Linux Privilege Escalation for Beginners": [291,292], 
                    "Advanced Web Hacking course": [293,294], "Movement, Pivoting, and Persistence": [295,296], 
                    "Practical-Bug-Bounty": [297,298], "Security Operations": [347,348,349], "PNPT Live Learn To Hack 2024": [350,351,352,353,354,355,356,357], 
                    "Beginner's-Guide-to-IoT-and-Hardware-Hacking": [358,359,360], "Mobile Application Penetration Testing": [361,362,], 
                    "Detection Engineering for Beginners": [363,364,365], "TCM Security The External Pentest Playbook": [366,367], "GRC Analyst Master Class": [368,369,370], 
                    "Open-Source-Intelligence-(OSINT)-Fundamentals": [371,372,], "Windows-Privilege-Escalation-for-Beginners": [373,374], 
                    "Python 201 for Hackers": [375,376], "Python 101 for Hackers": [377,378], "Practical Phishing Campaigns 2025": [385,386], "Internal Penetration Testing": [387,388], 
                    "Web Application Penetration Testing": [389,390], "Practical API Hacking": [391,392,393], " Linux 101": [394,395], " Practical Windows Forensics": [396,397,398], 
                    "Practical Malware Analysis & Triage": [399,400,401]},
    "INE": {"Web Application Penetration Testing Professional": [410,411,412,413,414,415,416], "Penetration Testing Professional": [417,418,419,420,421,422,423], 
            "CCNA 200-301": [424,425,426,427,428,429,430,431,432,434], "CyberOps Associate": [435,436,437,438,439], "Digital Forensics Professional (eCDFP)": [440,441], 
            "Advanced Penetration Testing": [442,443], "Advanced Web Application Penetration Testing": [444,445,446,447,448,449],},
    "EC_Council": {"Certified SOC Analyst Certification": [458,459,460,461,462,463], "Risk Management Approach and Practices": [466,467,468,469], "Certified Incident Handler (ECHIv3)": [470,471,472,473,474,475,476],
                     "Certified Ethical Hacker (CEHv12)": [477,478,479,480,481,482,483,484,485,486,487], "Certified SOC Analyst": [488,489,490,491,492,493,494], 
                     "Certified Threat Intelligence Analyst": [495,496,497,498,499,500,501,502,504], "Certified Application Security Engineer": [505,506,507,508,509]},
    "Offsec": {"1": [299], "2": [300]},
    "Sector7": {"1": [301]},
    "Pentester_Academy": {"1": [302], "2": [303], "3": [304]},
    "HTB_Academy": {"1": [17], "2": [18]},
    "SpecterOps": {"1": [19], "2": [20], "3": [21], "4": [22]},
    "Altered_Security": {"1": [23], "2": [24]},
    "Maltrak": {"1": [25]},
    "Cybr": {"1": [26], "2": [27]},
    "TrainSec": {"1": [28], "2": [29], "3": [30]}
}

# --- Keyboards ---
def get_main_menu_keyboard():
    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="🧩 Organized by Vendors", callback_data="vendors")],
        [InlineKeyboardButton(text="🗂 Organized by Niches", callback_data="niches")],
        [InlineKeyboardButton(text="📘 Bot Guide", callback_data="guide")],
    ])
    return keyboard

def get_vendors_keyboard():
    builder = InlineKeyboardBuilder()
    for vendor in VENDORS:
        builder.button(text=vendor.replace("_", " ").title(), callback_data=f"vendor_{vendor}")
    builder.adjust(3)
    return builder.as_markup()

def get_subbuttons_keyboard(vendor_key: str):
    subcategories = VENDOR_SUBBUTTONS.get(vendor_key, {})
    if not subcategories:
        return None
    builder = InlineKeyboardBuilder()
    for sub_name in subcategories:
        builder.button(text=sub_name, callback_data=f"{vendor_key}__{sub_name}")
    builder.button(text="⬅️ Back to Vendors", callback_data="vendors")
    builder.button(text="🏠 Main Menu", callback_data="main_menu")
    builder.adjust(1)
    return builder.as_markup()

# --- /start Command ---
@dp.message(Command("start"))
async def cmd_start(message: types.Message):
    if not is_authorized(message.from_user.id):
        await message.answer("🚫 Sorry, you are not authorized to use this bot.")
        print(f"Unauthorized access attempt by: {message.from_user.username} ({message.from_user.id})")
        return

    await message.answer(
        "👋 Welcome to the Cybersecurity Courses Bot!\n\nChoose an option below:",
        reply_markup=get_main_menu_keyboard()
    )

# --- Callback Query Handler ---
@dp.callback_query()
async def handle_callback(callback_query: types.CallbackQuery):
    if not is_authorized(callback_query.from_user.id):
        await callback_query.answer("🚫 Access Denied", show_alert=True)
        print(f"Unauthorized callback by: {callback_query.from_user.username} ({callback_query.from_user.id})")
        return

    data = callback_query.data

    # --- Main menu options ---
    if data == "vendors":
        await callback_query.message.answer("📚 Select a vendor:", reply_markup=get_vendors_keyboard())
    elif data == "niches":
        await callback_query.message.answer("🛠 Niche-based organization coming soon!")
    elif data == "guide":
        guide_text = (
            "📘 Bot Guide:\n\n"
            "1️⃣ Use the main menu to navigate.\n"
            "2️⃣ 'Organized by Vendors' shows files from specific vendors.\n"
            "3️⃣ 'Organized by Niches' will categorize by topics.\n"
            "4️⃣ Stay tuned for updates!"
        )
        await callback_query.message.answer(guide_text)
    elif data == "main_menu":
        await callback_query.message.answer("🏠 Main Menu:", reply_markup=get_main_menu_keyboard())

    # --- Vendor selected (show sub-buttons) ---
    elif data.startswith("vendor_"):
        vendor_key = data.replace("vendor_", "")
        sub_keyboard = get_subbuttons_keyboard(vendor_key)
        if sub_keyboard:
            await callback_query.message.answer(
                f"Select a category from *{vendor_key.replace('_',' ').title()}*:",
                reply_markup=sub_keyboard,
                parse_mode="Markdown"
            )
        else:
            await callback_query.message.answer("No sub-categories found.")

    # --- Sub-button selected (forward files) ---
    elif "__" in data:
        vendor_key, sub_name = data.split("__")
        files = VENDOR_SUBBUTTONS.get(vendor_key, {}).get(sub_name, [])
        if not files:
            await callback_query.message.answer("No files found for this category.")
        else:
            await callback_query.message.answer(f"📦 Sending files for *{sub_name}*...", parse_mode="Markdown")
            for msg_id in files:
                try:
                    await bot.forward_message(
                        chat_id=callback_query.from_user.id,
                        from_chat_id=SOURCE_CHANNEL_ID,
                        message_id=msg_id
                    )
                    await asyncio.sleep(0.5)
                except Exception as e:
                    await callback_query.message.answer(f"⚠️ Error sending file: {e}")

    await callback_query.answer()

# --- Run Bot ---
async def main():
    print("🤖 Bot is running...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
