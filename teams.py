import pyautogui
import time

textes = ["SLAM", "SISR"]
bigboss = "Aurore"

bouton_x = [2891, 2878, 4325, 3440, 3573, 3594, 3880, 3858, 3836, 3800, 3894]
bouton_y = [246, 303, 210, 458, 664, 603, 989, 609, 598, 648, 875]
# bouton_x = [3495, 3858, 3836, 3800]
# bouton_y = [605, 598, 648, 875]
for texte in textes:
    print(bouton_x[1])
    for i in range(len(bouton_x)):
        if i == 4:
            print("oui")
            pyautogui.typewrite(texte, interval=0.05)
            pyautogui.press("enter")
            time.sleep(0.5)
        if i == 7:
            pyautogui.typewrite(bigboss, interval=0.05)
            pyautogui.press("enter")
            time.sleep(0.5)
        pyautogui.click(bouton_x[i], bouton_y[i])
        time.sleep(0.5)
        if i == 6:
            time.sleep(4)

    time.sleep(3)
