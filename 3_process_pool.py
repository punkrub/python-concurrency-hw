from concurrent.futures import ProcessPoolExecutor
import time

# ฟังก์ชันที่ต้องใช้แรงซีพียู (จำลองด้วยการหน่วงเวลา)
def worker(name):
    print(f"[{name}] เริ่มทำงานใน Process ใหม่...")
    time.sleep(2)
    return f"[{name}] ทำงานเสร็จแล้ว!"

# สำคัญ: ต้องมีบรรทัดนี้ใน Windows ไม่งั้นโปรแกรมพัง
if __name__ == '__main__':
    tasks = ["Process-1", "Process-2", "Process-3"]
    
    # สร้าง Process Pool (ให้จัดการ Process อัตโนมัติ)
    with ProcessPoolExecutor() as executor:
        # โยนงานทั้งหมดเข้าไปทำพร้อมกัน
        results = executor.map(worker, tasks)
    
    # แสดงผลลัพธ์
    for res in results:
        print(res)
        
    print("งาน Process Pool ทั้งหมดเสร็จสิ้น!")