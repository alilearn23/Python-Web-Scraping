# استيراد المكتبات اللازمة
import requests
from bs4 import BeautifulSoup
import pandas as pd

# رابط الموقع الأساسي
BASE_URL = "https://books.toscrape.com/catalogue/page-{}.html"

# قائمة لتخزين بيانات جميع الكتب
all_books = []

print("--- بدء جلب بيانات من جميع الصفحات ---")

# حلقة تمر على الصفحات من 1 إلى 100
for page_num in range(1, 101):
    url = BASE_URL.format(page_num)
    print(f"📄 جارٍ جلب الصفحة {page_num}...")

    try:
        response = requests.get(url)
        if response.status_code != 200:
            print(f"⚠️ الصفحة {page_num} غير موجودة (انتهت الصفحات).")
            break  # التوقف إذا وصلنا إلى نهاية الصفحات
        
        soup = BeautifulSoup(response.text, 'html.parser')
        books = soup.find_all('article', class_='product_pod')
        
        # إذا لم نجد كتبًا في الصفحة، نخرج من الحلقة
        if not books:
            print(f"⚠️ لا توجد كتب في الصفحة {page_num}. إنهاء العملية.")
            break

        for book in books:
            title = book.h3.a['title']
            price = book.find('p', class_='price_color').text.strip()
            availability = book.find('p', class_='instock availability').text.strip()

            all_books.append({
                "Title": title,
                "Price": price,
                "Availability": availability
            })

    except requests.exceptions.RequestException as e:
        print(f"حدث خطأ في الصفحة {page_num}: {e}")
        continue  # الانتقال للصفحة التالية

print(f"\n✅ تم استخراج بيانات {len(all_books)} كتابًا من الموقع.\n")

# حفظ البيانات في ملف CSV
df = pd.DataFrame(all_books)
df.to_csv('books.csv', index=False, encoding='utf-8-sig')

print("📁 تم حفظ البيانات في ملف books.csv بنجاح.")
