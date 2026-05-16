# E-commerce Web Data Ingestion Pipeline

โปรเจคระบบดึงข้อมูลสินค้าจากภายนอกผ่าน API แบบอัตโนมัติ (Data Ingestion) เพื่อนำข้อมูลสินค้าประเภท E-commerce ที่อยู่ในรูปแบบกึ่งโครงสร้าง (JSON/Semi-structured data) มาทำการแปลงข้อมูล (Data Flattening) และจัดเก็บลงในฐานข้อมูล Relational Database (SQL)

## 🛠️ Tech Stack ที่ใช้
- **Language:** Python 3.11
- **Libraries:** Requests, Pandas, SQLAlchemy
- **Database:** SQLite (SQL Relational Database)
- **Data Source:** DummyJSON API (Data Payload)

## 🔄 กระบวนการ ETL (Data Ingestion)
1. **Extract:** ใช้ `requests` ยิงไปที่ Public API เพื่อดึงข้อมูลสินค้าในรูปแบบ JSON Payload ซ้อนยุ่งเหยิง
2. **Transform:** ใช้ `pd.json_normalize()` ทำการ Flattening หรือแผ่ข้อมูลจากโครงสร้าง nested dictionary ออกมาเป็นตาราง และเลือกเก็บเฉพาะคอลัมน์สำคัญ เช่น ID, ชื่อสินค้า, หมวดหมู่, ราคา และคะแนนรีวิว พร้อมจัดการแปลงประเภทข้อมูลให้ถูกต้อง
3. **Load:** จัดเก็บข้อมูลที่พร้อมใช้งานเข้าสู่ตาราง `products_catalog` ในฐานข้อมูลแบบอัตโนมัติ