import pyautogui
import keyboard
import os


os.system('cls' if os.name == 'nt' else 'clear')

print("█▄ ▄█ █▀▀ █▀█ █ █ █▀█ █▄ ▄█ ▄▀▄ █▀▀ █▀█ █▀█ █▀▀")
print("█ ▀ █ █▄▄ █▀▀ ▀▄▀ █▀▀ █ ▀ █ █▀█ █▄▄ █▀▄ █▄█ ▄██")
print()
print("Minecraft PvP Macros by J1D1")
print()
print("This script was designed for Minecraft Bedrock Edition but can work on Java Edition as well.")
print()
x = input("Enter the key to left autoclick: ")
print("Setting left autoclick to:", x)
print("Done!")
y = input("Enter the key to right autoclick: ")
print("Setting right autoclick to:", y)
print("Done!")
print("Bridge doesn't work in Java Edition")
z = input("Enter the key to start bridge: ")
print("Setting bridge to:", z)
print("Done!")
a = input("Enter the key to start tunnel: ")
print("Setting tunnel to:", a)
print("Done!")
b = input("Enter the key to your obsidian: ")
print("Setting obsidian to:", b)
print("Done!")
c = input("Enter the key to your end crystal: ")
print("Setting end crystal to:", c)
print("Done!")
ç = input("Enter the key to stop everything: ")
print("Setting stop key to:", ç)
print("Done!")



os.system("cls")
print("Controls:")
print("Left Autoclick:", x)
print("Right Autoclick:", y)
print("Start Bridge:", z)
print("Start Tunnel:", a)
print("Obsidian:", b)
print("End Crystal:", c)
print("Stop Everything:", ç)

def bridge():
    pyautogui.mouseDown(button="right")
    pyautogui.keyDown("s")
def tunnel():
    pyautogui.keyDown("w")
    pyautogui.mouseDown(button="left")
def stop():
    pyautogui.keyUp("w")
    pyautogui.keyUp("s")
    pyautogui.mouseUp(button="left")
    pyautogui.mouseUp(button="right")
def leftautofunc():
    while True:
        pyautogui.click()
        if keyboard.is_pressed(ç):
            break
def rightautofunc():
    while True:
        pyautogui.rightClick()
        if keyboard.is_pressed(ç):
            break
def leftrightautofunc():
    for i in range(10):
        pyautogui.click()
        pyautogui.rightClick()
def crystalspam():
    pyautogui.keyDown("shift")
    pyautogui.keyDown("w")
    leftrightautofunc()
    pyautogui.keyUp("shift")
    pyautogui.keyUp("w")
def obsidiancrystalspam():
    pyautogui.rightClick()
    pyautogui.press(c)


while True:
    if keyboard.is_pressed(z):
        bridge()
    elif keyboard.is_pressed(x):
        leftautofunc()
    elif keyboard.is_pressed(y):
        rightautofunc()
    elif keyboard.is_pressed(a):
        tunnel()
    elif keyboard.is_pressed(b):
        obsidiancrystalspam()
    elif keyboard.is_pressed(c):
        crystalspam()
    elif keyboard.is_pressed(ç):
        stop()