import time

for i in range(3):
    print(f"Tohle je pokus {i+1}")
    if i < 2:
        time.sleep(2)
    