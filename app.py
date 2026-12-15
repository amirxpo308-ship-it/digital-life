
from flask import Flask, render_template

app = Flask(__name__)
def calculate_reading_time(page_id):
    import re
    from html import unescape

    file_path = f"templates/pages/page{page_id}.html"

    with open(file_path, "r", encoding="utf-8") as file:
        content = file.read()

    content = re.sub(r"\{%.*?%\}", "", content, flags=re.DOTALL)
    content = re.sub(r"\{\{.*?\}\}", "", content, flags=re.DOTALL)
    content = re.sub(r"<nav.*?</nav>", "", content, flags=re.DOTALL)
    content = re.sub(r"<[^>]+>", " ", content)

    content = unescape(content)
    words = content.split()

    return max(1, round(len(words) / 150))
@app.route("/")
def home():
    return render_template("index.html")

PAGE_TITLES = {
    1: "مقدمه و آشنایی با فضای مجازی",
    2: "تأثیر فضای مجازی بر زندگی فردی",
    3: "تأثیر فضای مجازی بر زندگی اجتماعی",
    4: "فضای مجازی و آموزش دانش‌آموزان",
    5: "تأثیر فضای مجازی بر سلامت جسمی و روانی",
    6: "تأثیر فضای مجازی بر فرهنگ و سبک زندگی",
    7: "اخبار جعلی و اطلاعات نادرست در فضای مجازی",
    8: "راهکارهای استفاده هوشمندانه از فضای مجازی",
    9: "نقش خانواده و مدرسه در استفاده صحیح از فضای مجازی",
    10: "سواد رسانه‌ای و اهمیت آن در زندگی دیجیتال",
    11: "آینده فضای مجازی و فناوری‌های نوین",
    12: "بررسی علمی تأثیر فضای مجازی بر زندگی انسان",
    13: "جمع‌بندی و نتیجه‌گیری نهایی پژوهش"
}


@app.route("/page/<int:page_id>")
def show_page(page_id):
    if page_id not in PAGE_TITLES:
        return "صفحه پیدا نشد", 404

    previous_page = page_id - 1 if page_id > 1 else None
    next_page = page_id + 1 if page_id < len(PAGE_TITLES) else None
    reading_time = calculate_reading_time(page_id)
    return render_template(
        f"pages/page{page_id}.html",
        page_id=page_id,
        page_title=PAGE_TITLES[page_id],
        reading_time=reading_time,
        previous_page=previous_page,
        next_page=next_page,
        previous_title=PAGE_TITLES.get(previous_page),
        next_title=PAGE_TITLES.get(next_page)
    )

if __name__ == "__main__":
    app.run(debug=True)
