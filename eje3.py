import pyfiglet                                  #--
from colorama import init, Fore, Back , Style    #--
                                                 #--
init()                                           #--
titulo = pyfiglet.figlet_format("JONATHAN")      #--
print(Fore.WHITE + titulo + Style.RESET_ALL)     #--
                                                 #--
                                                 #--
print(Fore.MAGENTA + "Eje3")                     #--
#----------------------------------------------------

def factorial(n):

    tmp = 1
    for i in range(n):
        tmp *= i+1
    return tmp

print(factorial(4))
print(factorial(20))