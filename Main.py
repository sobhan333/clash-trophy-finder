import easyocr
import pyautogui
import time
import winsound
import win32gui

# def open_window(window_title):
#     """Opens a specific window by its title.

#     Args:
#         window_title: The title of the window to open.
#     """
#     hwnd = win32gui.FindWindow(None, window_title)
#     if hwnd:
#         win32gui.ShowWindow(hwnd, 9)  #SW_RESTORE
#         win32gui.BringWindowToTop(hwnd)
#         win32gui.SetForegroundWindow(hwnd)
#     else:
#         print(f"Window with title '{window_title}' not found.")

def trophyloss(droptimes):
    # open_window("Clash of Clans")
    time.sleep(2)
    for i in range(droptimes):
        pyautogui.click(110, 970)
        time.sleep(0.1)
        pyautogui.click(1390, 700)
        time.sleep(6)
        pyautogui.click(340, 1000)
        time.sleep(0.4)
        pyautogui.click(120, 700)
        time.sleep(0.5)
        pyautogui.click(120, 850)
        time.sleep(0.3)
        pyautogui.click(1120, 670)
        time.sleep(0.3)
        pyautogui.click(960, 940)
        time.sleep(2)

def farmmode():
    
    trophies = 0
    gold = 0
    elixir = 0  
    delixir = 0

    TROPHYGOAL = 10
    ELIXIRGOAL = 300000
    GOLDGOAL = 100000
    DELICHGOAL = 100

    # def ocr_scan(image_path: str) -> str:
    #     reader = easyocr.Reader(['en'])
    #     result = reader.readtext(image_path, detail=0)
    #     #recognized_text = "".join(element[1] for element in result)
    #     return result[0]

    def ocr_scan(filename):
        reader = easyocr.Reader(['en'])
        result = reader.readtext(filename, detail=0)
        return result[0]



    def search_images():
        pass 



    open_window("Clash of Clans")
    time.sleep(0.1)
    pyautogui.click(100, 1000)
    time.sleep(0.1)
    pyautogui.click(1380, 600)

    # while (trophies < TROPHYGOAL) and (elixir < ELIXIRGOAL) and (gold < GOLDGOAL) and (delixir < DELICHGOAL):
        
    pyautogui.leftClick(1770, 820)
    time.sleep(6)
    # Capture the screen
    screenshot = pyautogui.screenshot()


    # Define the region of interest 
    width, height = screenshot.size
    trophyregion = (80, 270, 140, 320)
    goldregion = (76, 120, 240, 160)
    elixirregion = (76, 170, 240, 210)
    delixirregion = (76, 210, 240, 270)


    # Crop the screenshot to the region of interest
    trophyshot = screenshot.crop(trophyregion)
    goldshot = screenshot.crop(goldregion)
    elixirshot = screenshot.crop(elixirregion)
    delixirshot = screenshot.crop(delixirregion)

    # Save the cropped screenshot to a temporary file
    tempelixir = "tempelix.png"
    # elixirshot.save(tempelixir)

    tempgold = "tempgold.png"
    # goldshot.save(tempgold)

    tempdelixir = "tempdelixir.png"
    # delixirshot.save(tempdelixir)

    temptrophy = "temptrophy.png"
    # trophyshot.save(temptrophy)

    print("test print" ,ocr_scan(tempdelixir))


    # Perform OCR on the temporary file
    delixirscan = ocr_scan(tempdelixir)
    goldscan = ocr_scan(tempgold)
    elixirscan = ocr_scan(tempelixir)
    trophysscan = ocr_scan(temptrophy)
    time.sleep(4)

    #print all of the scans
    print ("Trophy Scan: " + str(trophysscan))
    print ("Gold Scan: " + str(goldscan))
    print ("Elixir Scan: " + str(elixirscan))
    print ("Dark Elixir Scan: " + str(delixirscan))
    print("+_+_+_+_+_+_+_+_+_+_+_+_+_+_+_+_+_+_+_+_+_+_+_+_+_+_+")
    #add fix for not recognizing the number or is not integer
    if trophysscan.isdigit() == True and elixirscan.isdigit() == True and goldscan.isdigit() == True and delixirscan.isdigit() == True:
        delixirscan = int(delixirscan)
        goldscan = int(goldscan)
        elixirscan = int(elixirscan)
        trophies = int(trophysscan)
    else: 
        trophies = 0
        goldscan = 0
        elixirscan = 0
        delixirscan = 0
        print ("Error: Unable to read the numbers.")

    print ("Trophies: " + str(trophies))
    print ("Gold: " + str(gold))
    print ("Elixir: " + str(elixir))
    print ("Dark Elixir: " + str(delixir))

    winsound.Beep(frequency=400, duration=200)  # Beep for 500 ms at 1000 Hz
    winsound.PlaySound("sound.wav", winsound.SND_FILENAME)



choice = input("1.farm mode/n2.trophy loss: ")
if choice == "1":
    print("Farm mode selected")
    farmmode()
elif choice == "2":
    print("Trophy loss selected")
    droptimes = int(input("Enter the number of times to drop trophies: "))
    trophyloss(droptimes)