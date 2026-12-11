# แบบฝึกหัด: การประมวลผลพร้อมกันในโปรแกรมเครือข่าย (Concurrent Network Programming)

รายวิชา: [ใส่ชื่อรายวิชา เช่น การโปรแกรมเครือข่ายคอมพิวเตอร์]
เสนอ: [ใส่ชื่ออาจารย์ผู้สอน]
จัดทำโดย: [ชื่อ-นามสกุล เจตรินทร์ ลิไพ] รหัสนักศึกษา [ุ6814952036]

---

## 📌 สรุปแบบฝึกหัด
Repository นี้จัดทำขึ้นเพื่อส่งแบบฝึกหัดเรื่อง Concurrency ในเครือข่ายคอมพิวเตอร์ ประกอบไปด้วย 2 ส่วนหลักคือ:
1. **Multithreading** - การดาวน์โหลดข้อมูลพร้อมกันด้วยการแบ่ง Thread
2. **Asynchronous Programming** - การใช้ `asyncio` และ `aiohttp` เพื่อดึงข้อมูลแบบไม่บล็อกการทำงาน (Non-blocking I/O)

---

## 📁 โครงสร้างโปรเจกต์
- [📂 Multithreading](./Multithreading) : บรรจุไฟล์ซอร์สโค้ดและรูปภาพของแบบฝึกหัดที่ 1
- [📂 Asynchronous](./Asynchronous) : บรรจุไฟล์ซอร์สโค้ดและรูปภาพของแบบฝึกหัดที่ 2

---

## ⚙️ วิธีการทดสอบและรันโปรแกรม

### 1. การติดตั้งไลบรารีที่จำเป็น

```bash
# ติดตั้งสำหรับการทดสอบ Multithreading
pip install requests

# ติดตั้งสำหรับการทดสอบ Asynchronous
pip install aiohttp
```

### ผลลัพธ์การทำงาน

**Multithreading**

<img width="905" height="246" alt="Screenshot 2026-12-11 103340" src="https://github.com/user-attachments/assets/aa770fc9-6c93-47d9-90bf-931a8b90ab87" />


**Asynchronous**

<img width="1919" height="1079" alt="Screenshot 2026-12-11 103401" src="https://github.com/user-attachments/assets/6c0266d3-0f1f-4691-9154-9d8634772567" />


