import pyfiglet                                  #--
from colorama import init, Fore, Back , Style    #--
                                                 #--
init()                                           #--
titulo = pyfiglet.figlet_format("JONATHAN")      #--
print(Fore.WHITE + titulo + Style.RESET_ALL)     #--
                                                 #--
                                                 #--
print(Fore.MAGENTA + "Eje5")                     #--
#----------------------------------------------------

def circle_area(radius):
    pi = 3.1415
    return pi*radius**2

def cilinder_volume(radius, high):


    return circle_area(radius)*high

print(cilinder_volume(3,5))