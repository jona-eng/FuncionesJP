import pyfiglet
from colorama import init, Fore, Back , Style

init()

titulo = pyfiglet.figlet_format("JONATHAN")
print(Fore.WHITE + titulo + Style.RESET_ALL)


print(Fore.MAGENTA + "Eje2")
#----------------------------------------------------

def greet(nombre):
    print('¡Hola ' + nombre +'!')
    return

greet('Alf')
greet('Python')