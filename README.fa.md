<p align="center">
  <img src="docs/brand/banner.svg" alt="Readme Palette - هر عدد باید از فایل بیاید">
</p>

<div align="center">

# Readme Palette

**هر عدد باید از فایل بیاید** · *One README format for every repository*

[![version](https://img.shields.io/badge/version-1.0.0-23D4D4?style=flat-square)](https://github.com/supremeloki/readme-palette/releases/tag/v1.0.0)
![tests](https://img.shields.io/badge/tests-33-23D4D4?style=flat-square)
![python](https://img.shields.io/badge/python-3.10%2B-23D4D4?style=flat-square)
![dependencies](https://img.shields.io/badge/dependencies-0-8C9B9F?style=flat-square)
![license](https://img.shields.io/badge/license-MIT-8C9B9F?style=flat-square)
[![contract](https://github.com/supremeloki/readme-palette/actions/workflows/contract.yml/badge.svg)](https://github.com/supremeloki/readme-palette/actions/workflows/contract.yml)

</div>

یک قالب ریدمی برای همهٔ مخزن‌ها: بنر، جدول وضعیت، نه سرفصل، آینهٔ فارسی و تستی که وقتی صفحه از کد عقب بیفتد می‌شکند.

ریدمی از یک راه خراب می‌شود: صفحه عددی را می‌گوید که کد دیگر آن را جابه‌جا نمی‌کند. این کیت به هر مخزن همان سرفصل‌ها را می‌دهد، یک فایل توکن که ظاهر را تعیین می‌کند، و یک تست قرارداد که وقتی نسخه، تعداد تست، ترتیب سرفصل، یک بلوک شل، یک لینک، یک بج، یک دارایی یا ارجاع کامیت از کد عقب بیفتد می‌شکند. هیچ‌کدام از این‌ها متن تو را نمی‌نویسد؛ فقط نمی‌گذارد صفحه دربارهٔ کد دروغ بگوید.

## 📊 وضعیت

| | | |
|---|---|---|
| 📦 نسخه | `1.0.0`، همان مقدار [`VERSION`](VERSION) | ![v](https://img.shields.io/badge/-1.0.0-23D4D4?style=flat-square) |
| 🧪 تست | 33 تست، همه سبز | ![t](https://img.shields.io/badge/tests-33%20green-23D4D4?style=flat-square) |
| 🐍 محیط | پایتون ۳٫۱۰ یا تازه‌تر، فقط کتابخانهٔ استاندارد | بدون وابستگی |
| ⚡ نقطهٔ ورود | `python palette/scaffold.py --target ../repo --name repo --lead Re --accent Po` | یک دستور |
| 📥 ورودی | مخزنی با پوشهٔ `tests/`؛ فایل `VERSION` را خود اسکافولد می‌نویسد | بدون شبکه، بدون حساب، بدون پایگاه داده |

📌 ادعا نمی‌شود: متن تو را نمی‌نویسد، سرفصل‌ها را جای تو انتخاب نمی‌کند، و ثابت نمی‌کند عددی که نوشتی درست است. صفحه را با کد مقایسه می‌کند و خطی را که اختلاف دارد نام می‌برد. عددها همچنان از تو می‌آیند.

## 🌐 زنده

🌐 **Live** — [supremeloki.github.io/readme-palette](https://supremeloki.github.io/readme-palette/) · صفحهٔ نمایش خودِ کیت، ساخته‌شده از همین توکن‌ها

*این خط بخشی از قالب است: هر پروژه‌ای که `--live` بگیرد نشانی خودش را همین‌جا می‌گیرد، و این مخزن به صفحهٔ بالا اشاره می‌کند.*

## 🧭 این چیست

<p align="center">
  <img src="docs/brand/about.jpg" alt="تصویر: یک تکنسین روی میز کار یک شهر مینیاتوری می‌سازد">
</p>

چهار فایل و یک تست. [`palette/tokens.json`](palette/tokens.json) رنگ، فونت، ترتیب سرفصل، ایموجی، واژه‌های ممنوع و جای هر دارایی را نگه می‌دارد. [`palette/brand.py`](palette/brand.py) همان فایل و [`palette/project.json`](palette/project.json) را به بنر و کارت لینک تبدیل می‌کند، قطعی، پس هر تغییر واقعی در SVG دیده می‌شود. [`palette/contract.py`](palette/contract.py) جفت صفحه را می‌خواند و فهرست مشکل برمی‌گرداند؛ تستی که فهرست خالی می‌خواهد، همان اجبار است.

- 🧩 **قطعه‌ها** — فایل توکن، فایل پروژه، رندرر، دو صفحه، و یک دستور که همه را روی مخزن دیگر می‌نشاند.
- 🔁 **حلقه** — توکن را عوض کن، صفحه را بنشان یا ویرایش کن، تست را اجرا کن. صفحه‌ای که عقب افتاده در چند ثانیه می‌شکند، نه در بازبینی.
- 🚫 **امتناع** — صفحه‌ای را تأیید نمی‌کند که عددش کهنه است، حتی وقتی عدد درست سه پاراگراف پایین‌تر در همان فایل آمده باشد.

همین امتناع، اولین باگ همین مخزن در پیش‌نویس قبلی‌اش بود: بررسی رشته‌ای شل، سلول غلط جدول را قبول کرد چون عدد درست جای دیگری بود.

کیت در [`docs/PRIOR-ART.md`](docs/PRIOR-ART.md) با سه پروژهٔ موجود ریدمی سنجیده می‌شود: یک مشخصه، یک قالب بصری و یک سازنده؛ هیچ‌کدام بعد از نوشته شدن صفحه آن را بررسی نمی‌کند.

🎞 بنر کشیده می‌شود، عکس نیست: خط‌چین‌های مدار راه می‌روند، درخشش نفس می‌کشد و یک اسکن نرم روی صفحه می‌گذرد؛ همه با SMIL داخل خود SVG، پس حتی وقتی گیت‌هاب آن را عکس ساده تحویل می‌دهد باز حرکت می‌کند. دو فونت به اندازهٔ همان حروفی که می‌کشد کوچک شده‌اند (۶ و ۸ کیلوبایت) و به شکل data URI جاسازی شده‌اند، پس تایپ روی سیستمی که هیچ‌کدام از آن دو فونت را ندارد هم همان است.

<img src="docs/brand/site.png" alt="The showcase page this kit renders" width="820">

## ⚙ چطور کار می‌کند

ترتیب ثابت است: توکن، بعد دارایی، بعد متن، بعد قرارداد. ویرایش دستی SVG تنها کاری است که تست عدم‌تغییر را می‌شکند، و این عمدی است.

| گام | فایل | چه چیزی را تعیین می‌کند |
|---|---|---|
| 1️⃣ | `palette/tokens.json` | پالت، فونت، نقش‌ها، نام سرفصل‌ها در دو زبان، واژه‌های ممنوع و جای هر دارایی |
| 2️⃣ | `palette/project.json` | نشان، شعار، تعریف، حالت نشان (`monogram`، `image`، `none`) |
| 3️⃣ | `palette/brand.py` | بنر و کارت لینک را از همان دو فایل می‌سازد |
| 4️⃣ | `README.md`، `README.fa.md` | متن، جدول وضعیت، ردیف بج، بلوک‌های شل، عکس و سایت خود پروژه |
| 5️⃣ | `palette/contract.py` | هر اختلاف بین دو صفحه و درخت را مشکل می‌داند؛ تست باید فهرست خالی ببیند |

🖼 هر مخزن عکس خودش را در 🧭 این چیست می‌گذارد. کیت یک جانگهدار و یک سوئیچ برای عوض کردنش دارد:

```bash
python palette/scaffold.py --target ../repo --name repo --lead Re --accent Po --about path/to/shot.jpg
```

🌐 پروژه‌ای که سایت خودش را دارد هم همین شکل را نگه می‌دارد. یک سوئیچ لینک را در جای ثابت می‌گذارد — یک خط زیر جدول وضعیت و یک بج هم‌خوان — پس سرفصلی اضافه نمی‌شود و دو مخزن هنوز شبیه هم خوانده می‌شوند:

```bash
python palette/scaffold.py --target ../repo --name repo --lead Re --accent Po --live https://repo.vercel.app
```

خط چنین چیزی می‌شود: `🌐 **Live** — [repo.vercel.app](https://repo.vercel.app)`. اگر سایت خود اپ نیست، `--live-label docs` یا `--live-label demo` بده. بدون `--live` نه خط می‌آید و نه بج.

## ⚡ شروع سریع

```bash
pipx install "git+https://github.com/supremeloki/readme-palette"
readme-contract --root ../your-repo
```

```bash
python palette/scaffold.py --target ../repo --name repo --lead Re --accent Po
python -m unittest discover -s tests -t tests
```

🚀 `pipx` سه فرمان را روی `PATH` می‌گذارد؛ مخزنی که `palette/` را دارد برای بررسی خودش به کلون نیاز ندارد. اسکافولد قالب را روی مخزن دیگری می‌نشاند. 🧪 تست قرارداد را روی همین مخزن اجرا می‌کند؛ عدد کهنه، سرفصل جابه‌جا، دارایی ناموجود یا ارجاع به کامیت ناموجود آن را می‌شکند.

## 🚫 حدود و ادعاهای نکرده

| ادعا نمی‌شود | چرا مهم است |
|---|---|
| ❌ اینکه متن خوب است | قرارداد توافق با کد را می‌سنجد، نه سلیقه را. |
| ❌ اینکه عددها درست‌اند | `VERSION` را می‌خواند و متدهای تست را می‌شمارد؛ نمی‌داند آن تست‌ها چیزی را می‌سنجند یا نه. |
| ❌ اینکه دو زبان یک چیز می‌گویند | فقط ترتیب سرفصل و بلوک‌های شل مقایسه می‌شود، نه معنا. |
| ❌ اینکه عکس مناسب است | فقط می‌سنجد فایلی که توکن نامش را برده وجود دارد، نه اینکه عکس خوب است. |
| ❌ اینکه پالت به هر پروژه‌ای بخورد | به مخزنی با فایل نسخه و تست می‌خورد. پروژهٔ فقط‌مستند چیزی برای شمردن ندارد. |

پرسش‌هایی که هنگام پذیرفتن کیت پیش می‌آید — کد خروج ۲، خطای ترتیب سرفصل، اینکه چرا `pip install` وجود ندارد — در [`docs/FAQ.md`](docs/FAQ.md) پاسخ داده شده‌اند.


## 🧪 تست‌ها

```bash
python -m unittest discover -s tests -t tests
python palette/contract.py --root .
```

🧪 سی‌وسه تست: مخزن همهٔ بررسی‌ها را پاس می‌کند؛ عدد کهنه، سرفصل جابه‌جا، بلوک شل متفاوت، لینک ناموجود، تصویر ناموجود، دارایی ناموجود، کامیت ناموجود، بج غلط، بج نسخهٔ غلط، واژهٔ ممنوع، خط 🌐 که بین دو صفحه فرق کند و بج مجوزی که با فایل `LICENSE` نمی‌خواند هر کدام گزارش می‌شوند؛ بنرِ کامیت‌شده با خروجی توکن‌ها یکی است؛ اسکافولد مخزنی می‌سازد که از همان اولین اجرا پاس می‌شود؛ اسکافولد جانگهدار را با عکس پروژه عوض می‌کند و توکن را روی همان نگه می‌دارد؛ اسکافولد سایت خود پروژه را روی هر دو صفحه می‌گذارد، سایتی را که خود اپ نیست برچسب می‌زند، صفحهٔ موجود را بدون `--force` جایگزین نمی‌کند و فونت‌های نمایشی را برای شعار تازه از نو می‌بُرد؛ بج نسخه هم روی هر دو صفحه باید همان باشد که `VERSION` می‌گوید؛ نویسنده هر دو SVG و صفحه‌ای را که از آن‌ها ساخته می‌شود می‌نشاند؛ فایل تحویلی [`tests/test_readme.py`](tests/test_readme.py) پیش از کپی شدن در مخزن دیگر همین‌جا پاس می‌شود؛ قرارداد از خط فرمان و به شکل یک شیء JSON هم پاسخ می‌دهد، روی عدد کهنه کد خروج ۱ و روی صفحهٔ ناموجود کد خروج ۲ می‌دهد؛ کارت لینک یک PNG ۱۲۰۰×۶۳۰ است و صفحه به آن اشاره می‌کند؛ صفحه بنر بی‌حرکت و مسیر کیبوردی هم می‌دهد؛ خط فرمان به `--version` پاسخ می‌دهد؛ کیت به شکل بسته‌ای با سه فرمان نصب می‌شود؛ نشان می‌تواند تصویر باشد یا نباشد؛ فایل توکن چهار رنگ، نه سرفصل به ترتیب و چهار مسیر دارایی موجود را نگه می‌دارد؛ و تازه‌ترین مدخل تاریخ‌دار [`CHANGELOG.md`](CHANGELOG.md) همان نسخهٔ `VERSION` است.

## ⭐ تاریخچهٔ ستاره

<a href="https://star-history.com/#supremeloki/readme-palette&Date"><img src="https://api.star-history.com/svg?repos=supremeloki/readme-palette&type=Date" width="820" alt="Star history chart" /></a>

## 📄 مجوز

با مجوز MIT منتشر شده: [`LICENSE`](LICENSE) را ببین. حق نشر ۲۰۲۶، S. Mohammad Masoumi. تگ `v1.0.0` نام این انتشار است و تگ‌های `v1.3.0` و `v1.4.0` پایین‌تر در تاریخچه می‌مانند؛ بج نسخه به [انتشار جاری](https://github.com/supremeloki/readme-palette/releases) اشاره می‌کند، تغییرها در [`CHANGELOG.md`](CHANGELOG.md) فهرست شده‌اند، دستورهایی که هر پول‌ریکوئست باید پاس کند در [`CONTRIBUTING.md`](CONTRIBUTING.md) آمده و گزارش امنیتی به [`SECURITY.md`](SECURITY.md) می‌رود. فایل‌ها را کپی کن، سرفصل‌ها را عوض کن، قرارداد را نگه دار؛ تمام هدف همین است.

<p align="center">
  <img src="docs/brand/hero.jpg" alt="نشان سازندهٔ MK18.Dev">
</p>

<p align="center">
<p align="center">
  <a href="https://buymeacoffee.com/mk18dev"><img src="https://img.buymeacoffee.com/button-api/?text=Buy%20me%20a%20coffee&emoji=%E2%98%95&slug=mk18dev&button_colour=23D4D4&font_colour=02080A&font_family=Poppins&outline_colour=02080A&coffee_colour=ffffff" alt="Buy me a coffee" height="44"></a>
</p>

<p align="center">
  📮 <a href="mailto:mk18.dev@gmail.com">mk18.dev@gmail.com</a> · 🧰 یکی از مخزن‌های MK18.Dev
</p>
