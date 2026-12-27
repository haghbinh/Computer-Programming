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
CONTENT = ["Part *", "img"]
HOME_NOTES = ""

# Label, title, one line about the part, folder of its sessions
PARTS = [
    ("بخش ۱", "الگوریتم و فلوچارت", "حل مسئله روی کاغذ، پیش از نوشتن کد.", "Part 1_Algorithms and Flowcharts"),
    ("بخش ۲", "شروع پایتون: شرط و حلقه", "ترجمهٔ فلوچارت به کد و اشکال‌زدایی.", "Part 2_Conditions and Loops"),
    ("بخش ۳", "رشته، تابع و لیست", "شکستن مسئله و نگه‌داری داده.", "Part 3_Strings Functions Lists"),
    ("بخش ۴", "جستجو، مرتب‌سازی و بازگشت", "الگوریتم‌های پایه و مقایسهٔ کارایی آن‌ها.", "Part 4_Search Sort Recursion"),
]


def sessions(folder):
    """Sessions of a folder, from the names of the notes: 'جلسه 09 - حلقه شرطی.md'.

    Old copies ('_' instead of a half-space, Dropbox conflicts) are left out.
    """
    found = []
    for p in sorted((ROOT / folder).glob("جلسه *.md")):
        m = re.match(r"جلسه (\d+) - (.+)", p.stem)
        if m and "_" not in p.stem and "conflicted copy" not in p.stem:
            n = int(m[1])
            found.append(Session(m[2], f"{folder}/{p.name}", f"session-{n:02d}.pdf", number=fa(n)))
    return found


def parts():
    return [Part(label, title, text, sessions(folder)) for label, title, text, folder in PARTS]
