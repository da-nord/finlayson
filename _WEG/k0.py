import os, sys
import subprocess
import threading
import webbrowser
import tkinter as tk
from tkinter import Menu
from tkinter import Button, Tk

import time


import subprocess
# subprocess.Popen('C:\\Windows\\System32\\calc.exe')



def menu():
    #notepad++ moet in PATH zitten
    # Replace 'a.py' with the full path if needed
    script_path = r".\menu.txt"
    notepad_path = r"C:\Program Files\Notepad++\notepad++.exe" 
    subprocess.run([notepad_path, script_path])



def begin():
    #notepad++ moet in PATH zitten
    # Replace 'a.py' with the full path if needed
    script_path = r".\0_READ_THIS.md"
    notepad_path = r"C:\Program Files\Notepad++\notepad++.exe" 
    subprocess.run([notepad_path, script_path]) 



def groceries():
    # Replace 'a.py' with the full path if needed
    script_path = r"w:\k\kivioja\kiviojacode\groceries.py"
    subprocess.Popen(["python", script_path])    
    
    
def shapes():
    # Replace 'a.py' with the full path if needed
    script_path = r"w:\k\kivioja\kiviojacode\shapes.py"
    subprocess.Popen(["python", script_path])        
    


def parasietpdf() :
    #notepad++ moet in PATH zitten
    # Replace 'a.py' with the full path if needed
    script_path = r".\parasiet.pdf"
    foxiteditor_path = r"C:\_\foxiteditor\PDFEdit.exe" 
    subprocess.run([foxiteditor_path, script_path])    
    


def dios():
    webbrowser.open('https://www.youtube.com/@KhristosLux')
    
def HL():
    webbrowser.open('https://heidelise.substack.com/')



def btcdirect_transacties():
    webbrowser.open('https://my.btcdirect.eu/nl-nl/transacties')
    
   
def moneromike():
    webbrowser.open('https://moneromike.com')
    
def nufitz():
    os.chdir("c:\\_\\nu")
    script_path = r"nufritzpyinstaller.pdf"
    notepad_path = r"C:\_\foxit reader\Foxit Reader.exe" 
    subprocess.run([notepad_path, script_path]) 
    

def fitzcrashcourse():
    webbrowser.open('https://www.martinfitzpatrick.com/courses/8/?lesson=10')

def bolbestellingen():
    webbrowser.open('https://www.bol.com/nl/nl/rnwy/account/bestellingen/overzicht/?bltgh=rQ3trO9oIEqlDdmmU81JrA.0_2.3.ToOrderOverview')
    
def divergentrumble():
    webbrowser.open('https://rumble.com/c/DivergentTruth/videos')
    
def divergentyoutube():
    webbrowser.open('https://www.youtube.com/@DaculLibertalia/videos')
    

def cmd():
    subprocess.Popen('c:\\windows\\system32\\cmd.exe')
    #threading.Thread(target=run_cmd).start()
    
def clear_screen():
    # Clear the console screen
    os.system('cls' if os.name == 'nt' else 'clear')


def remove_element(nums, val):
    k = 0  # Pointer for the position of the next element to keep
    for i in range(len(nums)):
        if nums[i] != val:
            nums[k] = nums[i]  # Move the element to the front
            k += 1  # Increment the count of elements kept
    return k



def begin():
    #notepad++ moet in PATH zitten
    # Replace 'a.py' with the full path if needed
    script_path = r".\0_READ_THIS.md"
    notepad_path = r"C:\Program Files\Notepad++\notepad++.exe" 
    subprocess.run([notepad_path, script_path])    
    


# D
def voorkant():
    webbrowser.open('https://blanzevents.wixsite.com/forgotten-disco-clas')

def achterkant():
    webbrowser.open('https://users.wix.com/signin?originUrl=https%3A%2F%2Fmanage.wix.com%2Fmy-account%2Fsites&postLogin=https%3A%2F%2Fmanage.wix.com%2Fmy-account%2Fsites&overrideLocale=en&forceRender=true')

def edit():
    webbrowser.open('https://editor.wix.com/html/editor/web/renderer/edit/5a2cb431-5e57-4aca-a273-9927017dfa74?metaSiteId=2957e890-a762-4b83-a2fd-c32bcc44c868')  


#F
def freefilesync():
    subprocess.Popen('C:\\Program Files\\FreeFileSync\\FreeFileSync.exe')



def fdc():
    webbrowser.open('https://forgottendiscoclassics.com')  
    
    

def run_script():
    # Replace 'a.py' with the full path if needed
    script_path = r"H:\__software\P\python\anemaet\tkinter\ccc tkinter goede volgorde code\code\a.py"
    subprocess.run(["python", script_path])


#N
def hyperdex():
    #notepad++ moet in PATH zitten
    # Replace 'a.py' with the full path if needed
    tc_path = r"C:\Program Files\UFM\UFM.exe" 
    script_path = r"h:\__software\o\obsidian\hyperdex"
    
    subprocess.run([tc_path, script_path])

def fitzpatrick():    
    tc_path = r"C:\Program Files\UFM\UFM.exe" 
    script_path = r"h:\f\fitzpatrick"
    
    subprocess.run([tc_path, script_path])

def menu():
    #notepad++ moet in PATH zitten
    # Replace 'a.py' with the full path if needed
    script_path = r".\menu.txt"
    notepad_path = r"C:\Program Files\Notepad++\notepad++.exe" 
    subprocess.run([notepad_path, script_path])

def piefpafpoeftekst1():
    #notepad++ moet in PATH zitten
    # Replace 'a.py' with the full path if needed
    script_path = r"h:\ccc\1.py"
    notepad_path = r"C:\Program Files\Notepad++\notepad++.exe" 
    subprocess.run([notepad_path, script_path])
    
def piefpafpoeftekstX():
    #notepad++ moet in PATH zitten
    # Replace 'a.py' with the full path if needed
    script_path = r"h:\ccc\x.py"
    notepad_path = r"C:\Program Files\Notepad++\notepad++.exe" 
    subprocess.run([notepad_path, script_path])
    
def k135p():
    ## Path to your script
    script_path = r".\135menu.py"
    subprocess.Popen(['python', script_path])
def k135i():
    #notepad++ moet in PATH zitten
    # Replace 'a.py' with the full path if needed
    script_path = r".\135.txt"
    notepad_path = r"C:\Program Files\Notepad++\notepad++.exe" 
    subprocess.run([notepad_path, script_path])


def k136():
    #notepad++ moet in PATH zitten
    # Replace 'a.py' with the full path if needed
    script_path = r".\136menu.py"
    notepad_path = r"C:\Program Files\Notepad++\notepad++.exe" 
    subprocess.run([notepad_path, script_path])
def k136p():
    ## Path to your script
    script_path = r".\136menu.py"
    subprocess.Popen(['python', script_path])
def k136i():
    #notepad++ moet in PATH zitten
    # Replace 'a.py' with the full path if needed
    script_path = r".\136.txt"
    notepad_path = r"C:\Program Files\Notepad++\notepad++.exe" 
    subprocess.run([notepad_path, script_path])


def k137i():
    #notepad++ moet in PATH zitten
    # Replace 'a.py' with the full path if needed
    script_path = r".\137i.txt"
    notepad_path = r"C:\Program Files\Notepad++\notepad++.exe" 
    subprocess.run([notepad_path, script_path])
def k137p():
    ## Path to your script
    script_path = r".\137p.py"
    subprocess.Popen(['python', script_path])
def k137s():
    #notepad++ moet in PATH zitten
    # Replace 'a.py' with the full path if needed
    script_path = r".\137p.py"
    notepad_path = r"C:\Program Files\Notepad++\notepad++.exe" 
    subprocess.run([notepad_path, script_path])



def k138i():
    #notepad++ moet in PATH zitten
    # Replace 'a.py' with the full path if needed
    script_path = r".\137i.txt"
    notepad_path = r"C:\Program Files\Notepad++\notepad++.exe" 
    subprocess.run([notepad_path, script_path])
def k138p():
    ## Path to your script
    script_path = r".\137p.py"
    subprocess.Popen(['python', script_path])

def protonmail():
    
    os.chdir("C:\\Users\\31651\\AppData\\Local\\proton_mail\\app-1.10.1")
    os.startfile("Proton Mail.exe") 

def protonwallet():
    webbrowser.open('https://wallet.proton.me/u/0/wallets/qvZjxg6MEvXqBk4rVu-PVXyIjOQWqgUSaQ-De93ybMwhXdraBkZdTQgu0k0PyFjzKJbVP0R3dyWYFXtlN2T9-g==')
    

    
    
def notepad():
    #notepad++ moet in PATH zitten
    # Replace 'a.py' with the full path if needed
    notepad_path = r"C:\Program Files\Notepad++\notepad++.exe" 
    subprocess.run(notepad_path)
    


def k139i():
    #notepad++ moet in PATH zitten
    # Replace 'a.py' with the full path if needed
    script_path = r".\137i.txt"
    notepad_path = r"C:\Program Files\Notepad++\notepad++.exe" 
    subprocess.run([notepad_path, script_path])
def k139p():
    ## Path to your script
    script_path = r".\137p.py"
    subprocess.Popen(['python', script_path])
def k139s():
    #notepad++ moet in PATH zitten
    # Replace 'a.py' with the full path if needed
    script_path = r".\137p.py"
    notepad_path = r"C:\Program Files\Notepad++\notepad++.exe" 
    subprocess.run([notepad_path, script_path])


def k140i():
    #notepad++ moet in PATH zitten
    # Replace 'a.py' with the full path if needed
    script_path = r".\140i.txt"
    notepad_path = r"C:\Program Files\Notepad++\notepad++.exe" 
    subprocess.run([notepad_path, script_path])
def k140p():
    ## Path to your script
    script_path = r".\140p.py"
    subprocess.Popen(['python', script_path])






#def k01p():
    ## Path to your script
    #script_path = r"H:\__software\P\python\anemaet\tkinter\01.py" # 09
    #subprocess.Popen(['python', script_path])

#def k02m():
    ## Path to your script
    #mp4_path = r"H:\__software\P\python\anemaet\tkinter\mp4\02.mp4" # 09
    #videolan_path = r"C:\Program Files\VideoLAN\VLC\vlc.exe"
    #subprocess.Popen([videolan_path, mp4_path])
#def k02n():
    ##notepad++ moet in PATH zitten
    ## Replace 'a.py' with the full path if needed
    #script_path = r"H:\__software\P\python\anemaet\tkinter\02.py"
    #notepad_path = r"C:\Program Files\Notepad++\notepad++.exe" 
    #subprocess.run([notepad_path, script_path])
#def k02p():
    ## Path to your script
    #script_path = r"H:\__software\P\python\anemaet\tkinter\02.py" # 09
    #subprocess.Popen(['python', script_path])


#def k03m():
    ## Path to your script
    #mp4_path = r"H:\__software\P\python\anemaet\tkinter\mp4\03.mp4" # 09
    #videolan_path = r"C:\Program Files\VideoLAN\VLC\vlc.exe"
    #subprocess.Popen([videolan_path, mp4_path])
#def k03n():
    ##notepad++ moet in PATH zitten
    ## Replace 'a.py' with the full path if needed
    #script_path = r"H:\__software\P\python\anemaet\tkinter\03.py"
    #notepad_path = r"C:\Program Files\Notepad++\notepad++.exe" 
    #subprocess.run([notepad_path, script_path])
#def k03p():
    ## Path to your script
    #script_path = r"H:\__software\P\python\anemaet\tkinter\03.py" # 09
    #subprocess.Popen(['python', script_path])


#def k04m():
    ## Path to your script
    #mp4_path = r"H:\__software\P\python\anemaet\tkinter\mp4\04.mp4" # 09
    #videolan_path = r"C:\Program Files\VideoLAN\VLC\vlc.exe"
    #subprocess.Popen([videolan_path, mp4_path])
#def k04n():
    ##notepad++ moet in PATH zitten
    ## Replace 'a.py' with the full path if needed
    #script_path = r"H:\__software\P\python\anemaet\tkinter\04.py"
    #notepad_path = r"C:\Program Files\Notepad++\notepad++.exe" 
    #subprocess.run([notepad_path, script_path])
#def k04p():
    ## Path to your script
    #script_path = r"H:\__software\P\python\anemaet\tkinter\04.py" # 09
    #subprocess.Popen(['python', script_path])


#def k05m():
    ## Path to your script
    #mp4_path = r"H:\__software\P\python\anemaet\tkinter\mp4\05.mp4" # 09
    #videolan_path = r"C:\Program Files\VideoLAN\VLC\vlc.exe"
    #subprocess.Popen([videolan_path, mp4_path])
#def k05n():
    ##notepad++ moet in PATH zitten
    ## Replace 'a.py' with the full path if needed
    #script_path = r"H:\__software\P\python\anemaet\tkinter\05.py"
    #notepad_path = r"C:\Program Files\Notepad++\notepad++.exe" 
    #subprocess.run([notepad_path, script_path])
#def k05p():
    ## Path to your script
    #script_path = r"H:\__software\P\python\anemaet\tkinter\05.py" # 09
    #subprocess.Popen(['python', script_path])


#def k06m():
    ## Path to your script
    #mp4_path = r"H:\__software\P\python\anemaet\tkinter\mp4\06.mp4" # 09
    #videolan_path = r"C:\Program Files\VideoLAN\VLC\vlc.exe"
    #subprocess.Popen([videolan_path, mp4_path])
#def k06n():
    ##notepad++ moet in PATH zitten
    ## Replace 'a.py' with the full path if needed
    #script_path = r"H:\__software\P\python\anemaet\tkinter\06.py"
    #notepad_path = r"C:\Program Files\Notepad++\notepad++.exe" 
    #subprocess.run([notepad_path, script_path])
#def k06p():
    ## Path to your script
    #script_path = r"H:\__software\P\python\anemaet\tkinter\06.py" # 09
    #subprocess.Popen(['python', script_path])


#def k07m():
    ## Path to your script
    #mp4_path = r"H:\__software\P\python\anemaet\tkinter\mp4\07.mp4" # 09
    #videolan_path = r"C:\Program Files\VideoLAN\VLC\vlc.exe"
    #subprocess.Popen([videolan_path, mp4_path])
#def k07n():
    ##notepad++ moet in PATH zitten
    ## Replace 'a.py' with the full path if needed
    #script_path = r"H:\__software\P\python\anemaet\tkinter\07.py"
    #notepad_path = r"C:\Program Files\Notepad++\notepad++.exe" 
    #subprocess.run([notepad_path, script_path])
#def k07p():
    ## Path to your script
    #script_path = r"H:\__software\P\python\anemaet\tkinter\07.py" # 09
    #subprocess.Popen(['python', script_path])


#def k08m():
    ## Path to your script
    #mp4_path = r"H:\__software\P\python\anemaet\tkinter\mp4\08.mp4" # 09
    #videolan_path = r"C:\Program Files\VideoLAN\VLC\vlc.exe"
    #subprocess.Popen([videolan_path, mp4_path])
#def k08n():
    ##notepad++ moet in PATH zitten
    ## Replace 'a.py' with the full path if needed
    #script_path = r"H:\__software\P\python\anemaet\tkinter\08.py"
    #notepad_path = r"C:\Program Files\Notepad++\notepad++.exe" 
    #subprocess.run([notepad_path, script_path])
#def k08p():
    ## Path to your script
    #script_path = r"H:\__software\P\python\anemaet\tkinter\08.py" # 09
    #subprocess.Popen(['python', script_path])


#def k09m():
    ## Path to your script
    #mp4_path = r"H:\__software\P\python\anemaet\tkinter\mp4\09.mp4" # 09
    #videolan_path = r"C:\Program Files\VideoLAN\VLC\vlc.exe"
    #subprocess.Popen([videolan_path, mp4_path])
#def k09n():
    ##notepad++ moet in PATH zitten
    ## Replace 'a.py' with the full path if needed
    #script_path = r"H:\__software\P\python\anemaet\tkinter\09.py"
    #notepad_path = r"C:\Program Files\Notepad++\notepad++.exe" 
    #subprocess.run([notepad_path, script_path])
#def k09p():
    ## Path to your script
    #script_path = r"H:\__software\P\python\anemaet\tkinter\09.py" # 09
    #subprocess.Popen(['python', script_path])
    
#def k10m():
    ## Path to your script
    #mp4_path = r"H:\__software\P\python\anemaet\tkinter\mp4\10.mp4" # 09
    #videolan_path = r"C:\Program Files\VideoLAN\VLC\vlc.exe"
    #subprocess.Popen([videolan_path, mp4_path])
#def k10n():
    ##notepad++ moet in PATH zitten
    ## Replace 'a.py' with the full path if needed
    #script_path = r"H:\__software\P\python\anemaet\tkinter\10.py"
    #notepad_path = r"C:\Program Files\Notepad++\notepad++.exe" 
    #subprocess.run([notepad_path, script_path])
#def k10p():
    ## Path to your script
    #script_path = r"H:\__software\P\python\anemaet\tkinter\10.py"
    #subprocess.Popen(['python', script_path])


#def k11m():
    ## Path to your script
    #mp4_path = r"H:\__software\P\python\anemaet\tkinter\mp4\11.mp4" # 09
    #videolan_path = r"C:\Program Files\VideoLAN\VLC\vlc.exe"
    #subprocess.Popen([videolan_path, mp4_path])

    
#def k11n():
    ##notepad++ moet in PATH zitten
    ## Replace 'a.py' with the full path if needed
    #script_path = r"H:\__software\P\python\anemaet\tkinter\11.py"
    #notepad_path = r"C:\Program Files\Notepad++\notepad++.exe" 
    #subprocess.run([notepad_path, script_path])

#def k11p():
    ## Path to your script
    #script_path = r"H:\__software\P\python\anemaet\tkinter\11.py" # 09
    #subprocess.Popen(['python', script_path])

##12
#def k12m():
    ## Path to your script
    #mp4_path = r"H:\__software\P\python\anemaet\tkinter\mp4\12.mp4" # 09
    #videolan_path = r"C:\Program Files\VideoLAN\VLC\vlc.exe"
    #subprocess.Popen([videolan_path, mp4_path])
#def k12n():
    ##notepad++ moet in PATH zitten
    ## Replace 'a.py' with the full path if needed
    #script_path = r"H:\__software\P\python\anemaet\tkinter\12.py"
    #notepad_path = r"C:\Program Files\Notepad++\notepad++.exe" 
    #subprocess.run([notepad_path, script_path])
#def k12p():
    ## Path to your script
    #script_path = r"H:\__software\P\python\anemaet\tkinter\12.py" # 09
    #subprocess.Popen(['python', script_path])

#def k13m():
    ## Path to your script
    #script_path = r"H:\__software\P\python\anemaet\tkinter\13.py" 
    ## Running the script
    #subprocess.Popen(['python', script_path])
#def k13n():
    ## Path to your script
    #script_path = r"H:\__software\P\python\anemaet\tkinter\20.py" 
    ## Running the script
    #subprocess.Popen(['python', script_path])
#def k13p():
    ## Path to your script
    #script_path = r"H:\__software\P\python\anemaet\tkinter\13.py" 
    ## Running the script
    #subprocess.Popen(['python', script_path])


#def k14m():
    ## Path to your script
    #mp4_path = r"H:\__software\P\python\anemaet\tkinter\mp4\14.mp4" 
    #videolan_path = r"C:\Program Files\VideoLAN\VLC\vlc.exe"
    #subprocess.Popen([videolan_path, mp4_path])
#def k14n():
    ##notepad++ moet in PATH zitten
    ## Replace 'a.py' with the full path if needed
    #script_path = r"H:\__software\P\python\anemaet\tkinter\14.py"
    #notepad_path = r"C:\Program Files\Notepad++\notepad++.exe" 
    #subprocess.run([notepad_path, script_path])
#def k14p():
    ## Path to your script
    #script_path = r"H:\__software\P\python\anemaet\tkinter\14.py" 
    #subprocess.Popen(['python', script_path])


#def k15m():
    ## Path to your script
    #mp4_path = r"H:\__software\P\python\anemaet\tkinter\mp4\15.mp4" 
    #videolan_path = r"C:\Program Files\VideoLAN\VLC\vlc.exe"
    #subprocess.Popen([videolan_path, mp4_path])
#def k15n():
    ##notepad++ moet in PATH zitten
    ## Replace 'a.py' with the full path if needed
    #script_path = r"H:\__software\P\python\anemaet\tkinter\15.py"
    #notepad_path = r"C:\Program Files\Notepad++\notepad++.exe" 
    #subprocess.run([notepad_path, script_path])
#def k15p():
    ## Path to your script
    #script_path = r"H:\__software\P\python\anemaet\tkinter\15.py" 
    #subprocess.Popen(['python', script_path])


#def k16m():
    ## Path to your script
    #mp4_path = r"H:\__software\P\python\anemaet\tkinter\mp4\16mp4" 
    #videolan_path = r"C:\Program Files\VideoLAN\VLC\vlc.exe"
    #subprocess.Popen([videolan_path, mp4_path])
#def k16n():
    ##notepad++ moet in PATH zitten
    ## Replace 'a.py' with the full path if needed
    #script_path = r"H:\__software\P\python\anemaet\tkinter\16py"
    #notepad_path = r"C:\Program Files\Notepad++\notepad++.exe" 
    #subprocess.run([notepad_path, script_path])
#def k16p():
    ## Path to your script
    #script_path = r"H:\__software\P\python\anemaet\tkinter\16.py" 
    #subprocess.Popen(['python', script_path])

#def k17m():
    ## Path to your script
    #mp4_path = r"H:\__software\P\python\anemaet\tkinter\mp4\17.py"
    #videolan_path = r"C:\Program Files\VideoLAN\VLC\vlc.exe"
    #subprocess.Popen([videolan_path, mp4_path])
#def k17n():
    ##notepad++ moet in PATH zitten
    ## Replace 'a.py' with the full path if needed
    #script_path = r"H:\__software\P\python\anemaet\tkinter\17.py"
    #notepad_path = r"C:\Program Files\Notepad++\notepad++.exe" 
    #subprocess.run([notepad_path, script_path])
#def k17p():
    ## Path to your script
    #script_path = r"H:\__software\P\python\anemaet\tkinter\17py" 
    #subprocess.Popen(['python', script_path])


#def k18m():
    ## Path to your script
    #mp4_path = r"H:\__software\P\python\anemaet\tkinter\mp4\18.py"
    #videolan_path = r"C:\Program Files\VideoLAN\VLC\vlc.exe"
    #subprocess.Popen([videolan_path, mp4_path])
#def k18n():
    ##notepad++ moet in PATH zitten
    ## Replace 'a.py' with the full path if needed
    #script_path = r"H:\__software\P\python\anemaet\tkinter\18.py"
    #notepad_path = r"C:\Program Files\Notepad++\notepad++.exe" 
    #subprocess.run([notepad_path, script_path])
#def k18p():
    ## Path to your script
    #script_path = r"H:\__software\P\python\anemaet\tkinter\18.py" 
    #subprocess.Popen(['python', script_path])

#def k19m():
    ## Path to your script
    #mp4_path = r"H:\__software\P\python\anemaet\tkinter\mp4\19.py"
    #videolan_path = r"C:\Program Files\VideoLAN\VLC\vlc.exe"
    #subprocess.Popen([videolan_path, mp4_path])
#def k19n():
    ##notepad++ moet in PATH zitten
    ## Replace 'a.py' with the full path if needed
    #script_path = r"H:\__software\P\python\anemaet\tkinter\19.py"
    #notepad_path = r"C:\Program Files\Notepad++\notepad++.exe" 
    #subprocess.run([notepad_path, script_path])
#def k19p():
    ## Path to your script
    #script_path = r"H:\__software\P\python\anemaet\tkinter\19.py" 
    #subprocess.Popen(['python', script_path])


#def k20m():
    ## Path to your script
    #mp4_path = r"H:\__software\P\python\anemaet\tkinter\mp4\20.py"
    #videolan_path = r"C:\Program Files\VideoLAN\VLC\vlc.exe"
    #subprocess.Popen([videolan_path, mp4_path])
#def k20n():
    ##notepad++ moet in PATH zitten
    ## Replace 'a.py' with the full path if needed
    #script_path = r"H:\__software\P\python\anemaet\tkinter\20.py"
    #notepad_path = r"C:\Program Files\Notepad++\notepad++.exe" 
    #subprocess.run([notepad_path, script_path])
#def k20p():
    ## Path to your script
    #script_path = r"H:\__software\P\python\anemaet\tkinter\20.py" 
    #subprocess.Popen(['python', script_path])


def k0():
    # Path to your script
    script_path = r"0.py"
    # Running the script
    subprocess.Popen(['python', script_path])    


def inuitgold():
    # Path to your script
    script_path = r"h:\ccc\inuit-goud.py"
    # Running the script
    subprocess.Popen(['python', script_path])


def plaatje(): #les 9 anemaet
    root=Tk()
    root.geometry("640x480")
    PIL_image=Image.open("ramesh.gif")
    render=Image.Tk.PhotoImage(PIL_image)
    img=Label(root,image=render)
    img.place(x=0,y=0)
    root.mainloop()

     

   
    


