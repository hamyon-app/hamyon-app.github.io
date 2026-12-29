"""Makes ru/ from index.html. Run after every change to index.html:  python3 build.py"""
import json, pathlib, re
root = pathlib.Path(__file__).parent
h = (root/"index.html").read_text()
U = "https://hamyon-app.github.io/"
def one(p, r):
    global h
    h, n = re.subn(p, lambda m: r, h, flags=re.S); assert n == 1, (n, p)
one(r'<html lang="uz">', '<html lang="ru" data-page="ru">')
one(r'<title>.*?</title>', '<title>Учёт расходов и доходов в сумах — бесплатное приложение Hamyon</title>')
one(r'<meta name="description" content=".*?">', '<meta name="description" content="Бесплатное приложение для учёта расходов: укажите доход за месяц, записывайте траты и узнайте, сколько сумов можно потратить сегодня. Без регистрации, работает без интернета.">')
one(r'<link rel="canonical" href=".*?">', f'<link rel="canonical" href="{U}ru/">')
one(r'<meta property="og:url" content=".*?">', f'<meta property="og:url" content="{U}ru/">')
one(r'<meta property="og:title" content=".*?">', '<meta property="og:title" content="Hamyon — учёт расходов в сумах">')
one(r'<meta property="og:description" content=".*?">', '<meta property="og:description" content="Узнайте, сколько можно потратить сегодня. Бесплатно, работает без интернета.">')
for f in ("icon-192.png", "icon-180.png"):
    one(f'href="{f}"', f'href="../{f}"')
one(r'register\("sw\.js"\)', 'register("../sw.js")')
one(r'<footer class="about">.*?</footer>', '''<footer class="about">
 <div><h2>Учёт расходов и доходов</h2><p>Hamyon — бесплатное приложение для учёта расходов в Узбекистане. Один раз укажите доход за месяц, записывайте траты в сумах, и приложение покажет, сколько можно потратить сегодня. Таблица в Excel не нужна.</p></div>
 <div><h2>Контроль расходов по категориям</h2><p>Смотрите, куда уходят деньги: продукты, транспорт, счета, рассрочка. Отложите накопления заранее и задайте месячный лимит для любой категории.</p></div>
 <div><h2>Приложение для расходов на телефон</h2><p>Работает на айфоне и Android прямо из браузера, устанавливается на главный экран и открывается без интернета. Данные хранятся только на вашем устройстве.</p><p style="margin-top:14px"><a href="../" lang="uz">Hamyon oʻzbek tilida</a></p></div>
</footer>''')
(root/"ru").mkdir(exist_ok=True)
(root/"ru"/"index.html").write_text(h)
m = json.loads((root/"manifest.webmanifest").read_text())
m.update(name="Hamyon – учёт расходов", description="Учёт расходов в сумах", lang="ru", id="/ru/", scope="../")
for i in m["icons"]: i["src"] = "../" + i["src"]
(root/"ru"/"manifest.webmanifest").write_text(json.dumps(m, ensure_ascii=False, indent=2) + "\n")
