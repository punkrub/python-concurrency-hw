import asyncio

# สร้างฟังก์ชันแบบ async
async def worker(name, delay):
    print(f"[{name}] เริ่มทำงาน...")
    await asyncio.sleep(delay) # สั่งให้รอแบบไม่บล็อกการทำงานอื่น
    print(f"[{name}] ทำงานเสร็จแล้ว! (ใช้เวลา {delay} วินาที)")

# ฟังก์ชันหลัก
async def main():
    # สั่งให้งานทำงานไปพร้อมๆ กัน (Concurrent)
    await asyncio.gather(
        worker("Async-1", 2),
        worker("Async-2", 3)
    )
    print("งาน Asyncio ทั้งหมดเสร็จสิ้น!")

# รันโปรแกรม
asyncio.run(main())