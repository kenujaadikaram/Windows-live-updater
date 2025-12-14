import subprocess
import tkinter as tk
from PIL import Image, ImageTk


width = 1920
height = 1080
root = tk.Tk()
root.title("BTFTT terminal intergrated  file manager and updater ")
root.geometry(f"{width}x{height}")


import ctypes, sys

def is_admin():
    try:
        return ctypes.windll.shell32.IsUserAnAdmin()
    except:
        return False

if not is_admin():
    # Re-run the script as admin
    ctypes.windll.shell32.ShellExecuteW(
        None, "runas", sys.executable, __file__, None, 1)
    sys.exit()

print("Running as admin!")



def f3():


    # Scan for updates
    subprocess.run(["powershell", "-Command", "UsoClient StartScan"], shell=True)

    # Download updates
    subprocess.run(["powershell", "-Command", "UsoClient StartDownload"], shell=True)

    # Install updates
    subprocess.run(["powershell", "-Command", "UsoClient StartInstall"], shell=True)

    print("Updates scanned, downloaded, and installed (where possible).")
    print("Reboot may still be required for some updates.")
    # Import module and check for updates
    subprocess.run([
        "Install-Module PSWindowsUpdate -Force -Confirm:$false"
        "powershell",
        "-Command",
        "Import-Module PSWindowsUpdate; Get-WindowsUpdate -AcceptAll -Install -IgnoreReboot"
    ], shell=True)

    print("Updates installed (reboot ignored, will be required later).")



settings = Image.open('settings.png').resize((50, 50))
settings = ImageTk.PhotoImage(settings)

    


bg_image = Image.open('360_F_695871006_kiJGsslOmA5BOEk9ET9QDYgNrfevMEoz.jpg').resize((width, height))
bg_photo = ImageTk.PhotoImage(bg_image)
bg_label = tk.Label(root, image=bg_photo)
bg_label.image = bg_photo  
bg_label.pack(fill=tk.BOTH, expand=True)
settingsl3 = tk.Button(root, image=settings,command=f3)
settingsl3.place(x=800, y=100) 
t3 = tk.Message(root, text="Updater                         ", width=500, font=("Arial", 16),bg="black", fg="white")
t3.place(x=860, y=110)
root.mainloop()

