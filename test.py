import os
import time
x = 1
def clear():
    os.system('cls')
while True:
    print(f"1 + {x} = {x + 1}")
    x += 1
    time.sleep(0.1)
    clear()
