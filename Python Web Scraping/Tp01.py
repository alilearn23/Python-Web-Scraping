# استيراد المكتبات اللازمة
import requests
from bs4 import BeautifulSoup
import pandas as pd

# رابط الموقع
URL = "https://books.toscrape.com"

# 1. جلب وعرض كود HTML
print("--- المهمة 1: عرض كود المصدر HTML ---")
try:
    response = requests.get(URL)
    response.raise_for_status() 

    html_content = response.text
    print("تم جلب كود HTML بنجاح.")
    print("---------------------------------------\n")

    # 2. استخراج البيانات باستخدام BeautifulSoup
    print("--- المهمة 2: استخراج بيانات الكتب ---")
    soup = BeautifulSoup(html_content, 'html.parser')
    
    # قائمة لتخزين بيانات الكتب
    books_data = []
    
    # البحث عن كل الكتب في الصفحة
    books = soup.find_all('article', class_='product_pod')

    for book in books:
        title = book.h3.a['title']
        price = book.find('p', class_='price_color').text
        availability = book.find('p', class_='instock availability').text.strip()
        
        books_data.append({
            "Title": title,
            "Price": price,
            "Availability": availability
        })

    print(f"تم استخراج بيانات {len(books_data)} كتاب.")
    print("---------------------------------------\n")

    # 3. حفظ النتائج في ملف CSV
    print("--- المهمة 3: حفظ النتائج في ملف CSV ---")
    df = pd.DataFrame(books_data)
    df.to_csv('books.csv', index=False, encoding='utf-8')
    
    print("تم حفظ البيانات بنجاح في ملف books.csv")
    print("---------------------------------------")

except requests.exceptions.RequestException as e:
    print(f"حدث خطأ: {e}")