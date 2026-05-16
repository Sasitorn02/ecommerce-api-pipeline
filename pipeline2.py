import requests
import pandas as pd
from sqlalchemy import create_engine

# ==========================================
# 1. EXTRACT (ดึงข้อมูลสินค้าจาก Public API)
# ==========================================
def extract_api_data():
    print("🔄 เริ่มต้นกระบวนการ Extract ข้อมูลจาก API...")
    
    # ลิงก์ API จำลองข้อมูลสินค้า E-commerce (ดึงมา 30 รายการ)
    api_url = "https://dummyjson.com/products"
    
    # ส่งคำขอ (GET Request) ไปยังลิงก์ปลายทาง
    response = requests.get(api_url)
    
    if response.status_code == 200:
        print("✅ เชื่อมต่อ API สำเร็จ ได้รับข้อมูลรูปแบบ JSON payload")
        data = response.json()  # แปลงข้อมูลที่ได้ให้อยู่ในรูปของ Python Dictionary/JSON
        return data['products'] # เลือกเจาะจงเอาเฉพาะก้อนข้อมูลที่ชื่อว่า 'products'
    else:
        print(f"❌ ดึงข้อมูลล้มเหลว โค้ดข้อผิดพลาด: {response.status_code}")
        return []

# ==========================================
# 2. TRANSFORM (แปลง JSON ซ้อน JSON ให้กลายเป็นตารางเรียบ ๆ)
# ==========================================
def transform_api_data(products_list):
    print("🧹 เริ่มต้นกระบวนการ Transform ข้อมูล...")
    
    # แปลงก้อนข้อมูล JSON (ที่ปกติจะซ้อนกันยุ่งเหยิง) ให้แผ่ออกมาเป็นตาราง DataFrame สวย ๆ
    df = pd.json_normalize(products_list)
    
    # เลือกเก็บไว้เฉพาะคอลัมน์สำคัญที่จำเป็นต้องใช้งานใน Database
    columns_to_keep = ['id', 'title', 'category', 'price', 'rating', 'stock', 'brand']
    df_filtered = df[columns_to_keep].copy()
    
    # คลีนข้อมูลเบื้องต้น: จัดการค่าว่างและแปลงประเภทข้อมูลให้ถูกต้อง
    df_filtered['brand'] = df_filtered['brand'].fillna("Unknown Brand")
    df_filtered['price'] = df_filtered['price'].astype(float)
    df_filtered['rating'] = df_filtered['rating'].astype(float)
    
    return df_filtered

# ==========================================
# 3. LOAD (จัดเก็บลงตาราง SQL)
# ==========================================
def load_to_database(df, db_name="ecommerce_data.db"):
    print("📥 เริ่มต้นกระบวนการ Load เข้าฐานข้อมูล SQL...")
    
    # เชื่อมต่อฐานข้อมูล SQLite ตัวใหม่ชื่อ ecommerce_data.db
    engine = create_engine(f"sqlite:///{db_name}")
    
    # โหลดเข้าตารางชื่อ 'products_catalog'
    df.to_sql('products_catalog', con=engine, if_exists='replace', index=False)
    print(f"✅ โหลดข้อมูลสินค้าสำเร็จเข้าตาราง 'products_catalog' ในฐานข้อมูล {db_name} เรียบร้อย!")

# ==========================================
# สั่งให้ระบบทำงานตามลำดับ
# ==========================================
if __name__ == "__main__":
    raw_products = extract_api_data()
    if raw_products:
        cleaned_products = transform_api_data(raw_products)
        load_to_database(cleaned_products)
        print("\n🏁 โปรเจค 2 ทำงานสำเร็จสมบูรณ์!")