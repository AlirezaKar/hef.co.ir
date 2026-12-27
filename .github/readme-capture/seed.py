from pathlib import Path

from django.conf import settings
from django.contrib.auth import get_user_model
from apps.app_account.models import TradingAccount

user = get_user_model().objects.create_user(
    username="demo-viewer", email="demo-viewer@example.invalid", password="readme-preview-local-only",
    first_name="کاربر", last_name="آزمایشی", phone_number="09000000000",
)
account = TradingAccount.objects.create(trading_acc_username="DEMO1042", broker="حساب آزمایشی")
account.users.add(user)
root = Path(settings.HISTORY_ROOT) / "History-DEMO1042"
root.mkdir(parents=True, exist_ok=True)
preview = Path("../preview")
preview.mkdir(exist_ok=True)

index = "Index_DEMO1042.htm"
daily = "Daily_DEMO1042_2026-03-08_to_2026-03-08.htm"
def page(title, content):
    return f"""<!doctype html>
<html lang="fa" dir="rtl"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>{title} | HEF</title>
<style>
*{{box-sizing:border-box}}body{{margin:0;background:#f4f6fb;color:#17233a;font:18px/1.7 Tahoma,Arial,sans-serif}}
main{{max-width:970px;margin:5vh auto;padding:24px}}header{{padding:30px;background:#172b52;color:#fff;border-radius:20px}}
header p,h1{{margin:.25rem 0}}h1{{font-size:clamp(2rem,4vw,3rem)}}section{{margin-top:24px;background:white;padding:28px;border:1px solid #dfe5f1;border-radius:16px;overflow:auto}}
a{{color:#204983}}a.report{{display:block;background:#edf3fd;padding:15px 20px;font-weight:bold;border-radius:9px}}
table{{width:100%;border-collapse:collapse;min-width:500px}}th,td{{text-align:right;padding:12px;border-bottom:1px solid #e6eaf2}}
.note{{color:#455570}}.amount{{direction:ltr;unicode-bidi:isolate}}
</style><body><main><header><p>پورتال تاریخچه HEF · حساب DEMO1042</p><h1>{title}</h1>
<p>پیش‌نمایش با داده‌های ساختگی</p></header>{content}</main></body></html>"""

pages = {
    index: page("فهرست گزارش‌ها", f'<section><h2>گزارش‌های روزانه</h2><a class="report" href="{daily}">مشاهدهٔ گزارش روزانه · <bdi>۲۰۲۶/۰۳/۰۸</bdi></a></section>'),
    daily: page("گزارش روزانه", f"""<section><p><a href="{index}">بازگشت به فهرست گزارش‌ها</a></p>
<h2>معاملات نمونه · ۸ مارس ۲۰۲۶</h2><table><thead><tr><th>زمان</th><th>نماد</th><th>نوع</th><th>نتیجهٔ نمونه</th></tr></thead>
<tbody><tr><td>۰۹:۱۵</td><td>EUR/USD</td><td>خرید</td><td class="amount">+24.00</td></tr>
<tr><td>۱۱:۴۰</td><td>GBP/USD</td><td>فروش</td><td class="amount">−8.50</td></tr>
<tr><td>۱۳:۲۰</td><td>EUR/USD</td><td>خرید</td><td class="amount">+10.20</td></tr></tbody></table>
<p class="note">ارقام صرفاً برای نمایش نحوهٔ مرور گزارش هستند.</p></section>"""),
}
for filename, content in pages.items():
    (root / filename).write_text(content, encoding="utf-8")
    (preview / filename).write_text(content, encoding="utf-8")
