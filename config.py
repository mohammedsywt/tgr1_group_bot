import os

# يُفضّل تمرير BOT_TOKEN و OWNER_ID عبر متغيرات البيئة (Environment Variables)
BOT_TOKEN = os.getenv("BOT_TOKEN", "").strip()
OWNER_ID = int(os.getenv("OWNER_ID", "0"))
# المنطقة الزمنية (دمشق / حمص)
TIMEZONE = "Asia/Damascus"

# أوقات فتح وإغلاق المجموعة تلقائياً
OPEN_HOUR = 8
OPEN_MINUTE = 0
CLOSE_HOUR = 0  # 12:00 منتصف الليل
CLOSE_MINUTE = 0

# إحداثيات مدينة حمص (للطقس وأوقات الصلاة)
HOMS_LAT = 34.7324
HOMS_LON = 36.7137
HOMS_CITY = "Homs"
HOMS_COUNTRY = "Syria"

# إعدادات الحماية والإنذارات ومكافحة الإغراق
MAX_WARNINGS = 3
WARN_MUTE_HOURS = 24
FLOOD_MAX_MESSAGES = 5
FLOOD_WINDOW_SECONDS = 8
FLOOD_MUTE_MINUTES = 15
DEFAULT_WELCOME_ENABLED = True
DEFAULT_WELCOME_TEXT = "أهلاً بك {name} في المجموعة، نرجو الالتزام بقوانين الدردشة."

# القوائم الافتراضية (تُحفظ تلقائياً في ملف bot_data.json ويمكن تعديلها من البوت)
DEFAULT_ABUSIVE_WORDS = ["كلب", "حمار", "امك", "ابوك", "وسخ", "جحش"]
DEFAULT_BAN_WORDS = ["بلوك", "خاص"]