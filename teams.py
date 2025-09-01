import pyautogui as pg
import time

textes = ["SLAM", "SISR"]
steps = ["Teams", "CreateTeam"]
bigboss = "Aurore"

for s in steps:
    pos = pg.locateCenterOnScreen(f"{s}.png", confidence=0.85)
    if pos:
        pg.click(pos)
        print("Clic effectué sur l'image !")
    else:
        print("Image introuvable à l'écran.")
    time.sleep(0.5)
