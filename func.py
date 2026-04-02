import os,sys
import tkinter as tk
from tkinter import Menu
import subprocess
import time
import matplotlib.pyplot as plt
#from playsound import playsound


def hoop(password):
    # Criteria
    special_ok = any(char in string.punctuation for char in password)
    number_ok = any(char.isdigit() for char in password)
    length_ok = len(password) >= 7

    # Check criteria
    if special_ok and number_ok and length_ok:
        return True
    else:
        hey = []
        if not special_ok:
            hey.append("missing special character")
        if not number_ok:
            hey.append("missing number")
        if not length_ok:
            hey.append("too short (minimum 7 characters)")

        print("your password is weak because: ")
        for reason in hey:
            print("-", reason)

        return False


def load_items():
    with open('hoppa.txt', 'r') as file:
        items = file.read().splitlines()  # Split by lines
        return items


def meepmeep():
    # Path to your script
    mp4_path = r"H:\ccc\meepmeep.mp303.mp4" # 09
    videolan_path = r"C:\Program Files\VideoLAN\VLC\vlc.exe"
    subprocess.Popen([videolan_path, mp4_path])


def ccc():
    #notepad++ moet in PATH zitten
    # Replace 'a.py' with the full path if needed
    script_path = r"H:\ccc\ccc.txt"
    notepad_path = r"C:\Program Files\Notepad++\notepad++.exe"
    subprocess.run([notepad_path, script_path])


def watwaar():
    #notepad++ moet in PATH zitten
    # Replace 'a.py' with the full path if needed
    script_path = r"H:\ccc\watwaar.csv"
    notepad_path = r"C:\Program Files\Notepad++\notepad++.exe"
    subprocess.run([notepad_path, script_path])


def epson():
    os.chdir("C:\\Program Files (x86)\\Epson Software\\Epson Printer Connection Checker")
    os.startfile("EPPCCMON.EXE")  
    

def zoeken():
    #notepad++ moet in PATH zitten
    # Replace 'a.py' with the full path if needed
    script_path = r"H:\ccc\zoeken.txt"
    notepad_path = r"C:\Program Files\Notepad++\notepad++.exe"
    subprocess.run([notepad_path, script_path])


def run_script():
    # Path to your script
    script_path = r"h:\ccc\inuit-goud.py"
    # Running the script
    subprocess.Popen(['python', script_path])


def inuitgold():
    # Path to your script
    script_path = r"h:\ccc\inuit-goud.py"
    # Running the script
    subprocess.Popen(['python', script_path])


def foldersort():

    # Path to your script
    script_path = r"h:\ccc\foldersort.py"
    # Running the script
    subprocess.Popen(['python', script_path])


def plaatje(): #les 9 anemaet
    root = Tk()
    root.geometry("640x480")
    PIL_image = Image.open("ramesh.gif")
    render = Image.Tk.PhotoImage(PIL_image)
    img = Label(root, image=render)
    img.place(x=0, y=0)
    root.mainloop()
#R


def speedcrunch():
    os.chdir("h:\\__software\\s\\speedcrunch")
    os.startfile("speedcrunch.exe")


#X
def plasboek():
    os.chdir("f:\\temp")
    os.startfile("plasmans.txt")



