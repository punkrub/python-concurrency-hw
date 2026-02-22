import threading
import time

# ฟังก์ชันจำลองการทำงาน
def worker(name, delay):
    print(f"[{name}] เริ่มทำงาน...")
    time.sleep(delay) # จำลองการใช้เวลาทำงาน
    print(f"[{name}] ทำงานเสร็จแล้ว! (ใช้เวลา {delay} วินาที)")

# สร้าง Thread 2 ตัว
t1 = threading.Thread(target=worker, args=("Thread-1", 2))
t2 = threading.Thread(target=worker, args=("Thread-2", 3))

# สั่งให้ Thread เริ่มทำงานพร้อมกัน
t1.start()
t2.start()

# รอให้ทั้ง 2 Thread ทำงานเสร็จก่อนไปบรรทัดต่อไป
t1.join()
t2.join()

print("งาน Threading ทั้งหมดเสร็จสิ้น!")