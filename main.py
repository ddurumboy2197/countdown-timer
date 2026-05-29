import threading
import time

class CountdownTimer:
    def __init__(self, seconds):
        self.seconds = seconds
        self.running = False

    def start(self):
        self.running = True
        threading.Thread(target=self.countdown).start()

    def countdown(self):
        while self.running and self.seconds > 0:
            minutes, seconds = divmod(self.seconds, 60)
            print(f"Qolgan vaqti: {minutes:02d}:{seconds:02d}", end='\r')
            time.sleep(1)
            self.seconds -= 1
        if self.running:
            print("\nVaqti tugadi!")

    def stop(self):
        self.running = False

# Misol foydalanish
timer = CountdownTimer(10)
timer.start()
time.sleep(5)
timer.stop()
```

Kodni ishlatish uchun quyidagicha qilishingiz mumkin:

1. Kodni yozib, `python` ni ishga tushiring.
2. Misol foydalanishni ko'ring.
3. `10` sonini `CountdownTimer` obyektiga berib, `start` metodi orqali countdownni boshlang.
4. 5 soniya o'tib, `stop` metodi orqali countdownni to'xtating.
