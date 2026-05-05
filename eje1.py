import pyfiglet                                  #--
from colorama import init, Fore, Back , Style    #--
init()                                           #--
titulo = pyfiglet.figlet_format("JONATHAN")      #--
print(Fore.WHITE + titulo + Style.RESET_ALL)     #--
print(Fore.MAGENTA + "Eje1")                     #--
#----------------------------------------------------

def greet():

    print('¡Hello Bro!')
    return

greet()
greet()
greet()

