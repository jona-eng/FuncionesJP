import pyfiglet                                  #--
from colorama import init, Fore, Back , Style    #--
                                                 #--
init()                                           #--
titulo = pyfiglet.figlet_format("JONATHAN")      #--
print(Fore.WHITE + titulo + Style.RESET_ALL)     #--
                                                 #--
                                                 #--
print(Fore.MAGENTA + "Eje4")                     #--
#----------------------------------------------------

def invoice(amount, vat=21):
    return amount + amount*vat/100

print(invoice(1000,10))
print(invoice(1000))