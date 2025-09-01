import pyautogui
import time

print("Bouge ta souris, fais Ctrl+C pour arrêter.")
while True:
    x, y = pyautogui.position()
    print(f"Position: x={x}, y={y}", end="\r")  # "\r" écrase la ligne précédente
    time.sleep(0.1)
