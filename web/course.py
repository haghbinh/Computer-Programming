"""Fundamentals of Computer Programming: details of the course website. Change them here only.

The other files in web/ are the same in the four course repositories, except
figure.svg (the picture at the top of the course page).
"""

import re

from kit import ROOT, Part, Session, fa

KEY = "cp"
COURSE_TITLE = "مبانی کامپیوتر و برنامه‌نویسی"
COURSE_EN = "Fundamentals of Computer Programming"
DESCRIPTION = "از الگوریتم و فلوچارت تا برنامه‌نویسی با پایتون. نیازی به دانش قبلی برنامه‌نویسی نیست."
FACTS = [
    ("مقطع", "کارشناسی آمار، ۴ واحد"),
    ("محتوا", "۳۰ جلسه در ۱۵ هفته"),
    ("ارزشیابی", "میان‌ترم ۵۰٪، پایان‌ترم ۵۰٪"),
]
COLOR, SPARK = "#8f3522", "#ffd9a0"
UNIT = "جلسه"
ALL_PDF = "all-sessions.pdf"
LOGO = "web/pgu_logo.png"
SITE_URL = "haghbinh.github.io/Computer-Programming"
CONTENT = ["جلسه *.md", "img"]
HOME_NOTES = ""

# Label, title, one line about the part, first and last session
PARTS = [
    ("بخش ۱", "الگوریتم و فلوچارت", "حل مسئله روی کاغذ، پیش از نوشتن کد.", 1, 10),
    ("بخش ۲", "شروع پایتون: شرط و حلقه", "ترجمهٔ فلوچارت به کد و اشکال‌زدایی.", 11, 18),
    ("بخش ۳", "رشته، تابع و لیست", "شکستن مسئله و نگه‌داری داده.", 19, 24),
    ("بخش ۴", "جستجو، مرتب‌سازی و بازگشت", "الگوریتم‌های پایه و مقایسهٔ کارایی آن‌ها.", 25, 30),
]


def parts():
    """Sessions, from the names of the notes: 'جلسه 09 - حلقه شرطی.md'.

    Old copies ('_' instead of a half-space, Dropbox conflicts) are left out.
    """
    notes = {}
    for p in sorted(ROOT.glob("جلسه *.md")):
        m = re.match(r"جلسه (\d+) - (.+)", p.stem)
        if m and "_" not in p.stem and "conflicted copy" not in p.stem:
            notes[int(m[1])] = Session(m[2], p.name, f"session-{int(m[1]):02d}.pdf", number=fa(int(m[1])))
    return [Part(label, title, text, [notes[n] for n in range(first, last + 1) if n in notes])
            for label, title, text, first, last in PARTS]
