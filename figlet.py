import sys
from pyfiglet import Figlet
import random

change = Figlet()

polices = change.getFonts() 

if len(sys.argv) == 1:
    mot  = random.choice(polices)
elif len(sys.argv) == 3:
   
    if sys.argv[1] not in ["-f", "--font"]:
        sys.exit("Invalid usage")
    if sys.argv[2] not in polices:
        sys.exit("Inavlid usage ")
    mot = sys.argv[2]
else:
    sys.exit("Invalid usage")
change.setFont(font=mot)
ya = input("INPUT : ")
resultat= change.renderText(ya)
print(f"OUTPUT : {resultat}")

