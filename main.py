"""
main.py: druhý projekt do Engeto Online Python Akademie

autor: Tomáš Zbořil
email: tomas.zboril@seznam.cz
"""
import random

def vitejte():
    print("Hi there!")
    print("-" * 47)
    print("I've generated a random 4 digit number for you.")
    print("Let's play a bulls and cows game.")

def tajne_cislo():    
    taj = list()
    prvni = random.randint(1,9)
    taj.append(prvni)
    
    while len(taj) < 4:
        cislo = random.randint(0,9)
        if cislo not in taj:
            taj.append(cislo)
    return taj

def kontrola(hrac):
    
    if not hrac.isdigit():
        print("Only numeric input is allowed.")
        return False   
    if len(hrac) != 4:
        print("You must enter exatly 4 digits.")
        return False
    if hrac[0] == "0":
        print("Number can't start with 0.")
        return False
    if len(set(hrac)) != 4:
        print("All numbers must be unique.")
        return False
    return True

def porovnani(tajne, hrac):  
    zadane = list(hrac)    
    cows = 0
    bulls = 0
    x = 0
    
    for cifra in zadane:
        if int(cifra) == (tajne[x]):
            bulls += 1
        elif int(cifra) in tajne:
            cows += 1
        x += 1 
    return bulls, cows

def mnozne(count, word):
    return f"{count}{word}" + ("" if count == 1 else "s")

def main():
    vitejte()
    tajne = tajne_cislo()
    pokusy = 0
    oddelovac = "-" * 47
    
    while True:
        print(oddelovac)
        hrac = input("Enter a number:\n")
        pokusy += 1

        if not kontrola(hrac):
            continue            
        
        bulls, cows = porovnani(tajne, hrac)

        if bulls == 4:
            print(oddelovac)
            print("Correct, you've guessed the right number")
            print(f"in {pokusy} guess{'es' if pokusy > 1 else ''}!") 
            print(oddelovac)
            print("That's amazing!")
            break
        else:
            print(f"{mnozne(bulls, ' bull')}, {mnozne(cows, ' cow')}")
              
if __name__ == "__main__":
    main()
    
   
    
   

