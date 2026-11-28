"""Intake rule — Ahmad, 2026-11-28.

Anything he forwards (a GitHub repo, an Instagram reel, a docs page, a tool) that could touch
our work — video, voice, images, music, AI, automation, publishing, anything worth even 1% —
follows this chain the same day. No waiting, no "later", no folder that never gets opened.
"""

INTAKE_RULE = """
## ۰. قانون پذیرش (۲۸ نوامبر ۲۰۲۶) — بدون استثنا

هر چیزی که احمد می‌فرستد — ریپوی گیت‌هاب، ریل اینستاگرام، لینک مستندات، ابزار — اگر حتی ۱٪
به کار ما (ویدیو، صدا، تصویر، موسیقی، هوش مصنوعی، اتوماسیون، انتشار) بخورد:

1. **یاد بگیر:** کلون/دانلود و واقعاً اجرا کن. اگر اجرا نشد، دلیلش با خطای دقیق نوشته شود.
2. **مستند کن:** `toolbox/tools/intake_repo.py` (ریپو) یا یک ورودی دستی در `index.md` با حکم
   `use / consider / watch / park / skip / dead` و **مدرک اجرا**: عدد، خروجی، لینک خروجی.
3. **به کار بگیر:** اگر `use` شد، در همان روز باید یک خروجی واقعی بدهد (ویدیو، صدا، تصویر،
   فایل). ابزاری که فقط ثبت شود و استفاده نشود، بدهی است نه دارایی.
4. **در چرخه بگذار:** اگر روزانه/هفتگی قابل تکرار است، job در `toolbox_daily_use.py` یا یک
   کرون بگیرد؛ نه اینکه به حافظهٔ یک آدم بماند.
5. **به‌روز بمان:** کرون `toolbox daily refresh` هر روز متادیتا را تازه می‌کند؛ عدد قدیمی‌تر
   از یک روز باگ است.

**جملهٔ صاحب کار:** «انبار نکن، ازش استفاده کن.» یعنی ورودی بدون خروجی پذیرفته نیست.

**شکاف شناخته‌شده (۲۸ نوامبر):** ۲۳۴ ریپوی فرستاده‌شده روی دیسک ثبت‌نشده بودند؛ از ۲۹ نوامبر
روزی ۱۰ مورد با `intake_backlog.py` ثبت می‌شود تا صفر شود.
"""

# One line per channel used inside the daily brief, so the rule is visible every morning.
REMINDER_LINE = "قانون پذیرش: هر چیزی که فرستادم → اجرا، مستند در toolbox/index.md، یک خروجی واقعی، بعد چرخه. انبار ممنوع."
