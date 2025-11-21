
import webbrowser # importerer webbrowser, at du kan åpne nettside gjennom python
import urllib # liste med alle ureller som kan brukes med f.eks webbrowser
import pyfiglet 
from colorama import Fore, Back, Style
import subprocess
import platform

f = pyfiglet.figlet_format("Pysploit", font="slant")


def nettside(): #definerer en funksjon sånn at man kan bruke de om igjen og at det er mer ryddig
    print("\n")  
    input2 = input("enter URL: ")  # lar deg skrive inn noe
    webbrowser.open(input2) # åpner nettleseren

def notfound():
    print("finnes ikke")

def Kalkulator():  # definerer funksjonen
    print("\n")
    print("Velkommen til kalkulator")
    print("1. gange")
    print("2. dele")
    print("3. pluss")
    print("4. minus")
    print("\n")
    operasjon = int(input("Velg regne operasjon: ")) # definerer en variabel 
    print("\n")
    tall1 = float(input("Tall1: "))
    tall2 = float(input("Tall2: "))
    if operasjon == 1:   #if altså hvis input er samme som inni if funksjonen vil noe skje
        svar = tall1*tall2
    if operasjon == 2:
        svar = tall1/tall2
    if operasjon == 3:
        svar = tall1+tall2
    if operasjon == 4:
        svar = tall1-tall2
    elif operasjon > 4:
        print("Ugyldig operasjon")
        return Kalkulator()
    
    print("\n")
    print(svar) # printer ut svaret
    print("\n")
    print("1. Exit")
    print("2. start igjen")
    valg = int(input()) 
    if valg == 1:
        main() #hvis 1 skjer så vil main funksjonen kjøres
    if valg == 2:
        Kalkulator()

def ping_server():
    print("\n")
    host = input("Host eller IP til ping: ").strip()
    if not host:
        print("Ingen host skrevet."); return
    count_flag = "-n" if platform.system().lower().startswith("win") else "-c"
    cmd = ["ping", count_flag, "1", host]
    try:
        proc = subprocess.run(cmd, capture_output=True, text=True, timeout=10)
        print(proc.stdout)
        print("Ping OK." if proc.returncode == 0 else "Ping feilet.")
    except FileNotFoundError:
        print("Ping kommando ikke funnet.")
    except subprocess.TimeoutExpired:
        print("Ping timet ut.")
    main()
    
def side():
    print("\n")
    print("phishing templates:")
    print("1. Facebook")
    print("2. Instagram")
    print("3. Google")
    print("4. Tilbake")
    print("\n")
    valg1 = int(input("Valg: "))
    if valg1 == 1:
        webbrowser.open("facebook\index.html")
        return side()
    if valg1 == 2:
        webbrowser.open("Insta-login-main\index.html")
        return side()
    if valg1 == 3:
        webbrowser.open("google\index.html")
        return side()
    if valg1 == 4:
        return main()
    else:
        notfound()
        return side()
    



def main():  #definerer hoved funksjonen altså det du ser først
    print("Welcome to pysploit/requirements.txt")  
    input("press any key to continue...")
    print("\n")
    print("1. Åpne nettside")
    print("2. Kalkulator")
    print("3. Ping en server")
    print("4. phishing templates")
    print("5. Exit")
    print("\n")
    input1 = int(input("Valg: ")) #valg 
    if input1 == 1:
        nettside() #hvis 1 er sant så vil det åpne funksjonen for nettside.
    if input1 == 2:
        Kalkulator()
    if input1 == 3:
        ping_server()
    if input1 == 4:
        side()
    if input1 == 5:
        exit()
    else:
        notfound()

print(Fore.RED + f)
main() # åpner main med en gang du starter scriptet




