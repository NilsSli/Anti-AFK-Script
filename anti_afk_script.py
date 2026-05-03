import keyboard
import threading
import time
import sys

running = False
switch = False

def press_w_loop():
    global running
    global switch
    while True:
        if running:
            if switch:
                keyboard.press('w')
                time.sleep(.2)   
                keyboard.release('w')
                print("W losgelassen")

                switch = False
            else:
                keyboard.press('s')
                time.sleep(.2)   
                keyboard.release('s')
                print("W losgelassen")

                switch = True

            time.sleep(10)  

def toggle():
    global running
    running = not running
    print("Aktiviert" if running else "Deaktiviert")

def kill_script():
    print("Script wird beendet...")
    sys.exit(0)

# Hotkeys
keyboard.add_hotkey('F1', toggle)
keyboard.add_hotkey(',' ,kill_script)

# Thread starten
thread = threading.Thread(target=press_w_loop, daemon=True)
thread.start()

print("F1 = Start/Stop | , = Beenden")

# Programm am Leben halten
keyboard.wait()
