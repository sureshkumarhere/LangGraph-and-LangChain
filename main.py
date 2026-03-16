import pyautogui
import time

while True:
    screen_width, screen_height = pyautogui.size()

    # mid screen position
    x = screen_width // 2
    y = screen_height // 2

    pyautogui.click(x, y)
    screen_width, screen_height = pyautogui.size()

    # press enter
    pyautogui.press('tab', presses=29)
    
    pyautogui.press('enter')                                                                                                                                                
                                                                                            


    # wait 7 seconds
    time.sleep(7)
