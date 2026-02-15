import time
import sys

# -------- EFECTO DE TEXTO LENTO --------
def texto_lento(texto, velocidad=0.03):
    for letra in texto:
        print(letra, end="", flush=True)
        time.sleep(velocidad)
    print()

# -------- FINAL DEL JUEGO --------
def fin_del_juego():
    texto_lento("\n--- es hora de despertar ---", 0.05)
    texto_lento(f"Así es como {nombre} muere...", 0.05)
    texto_lento("-- ¿Quieres intentarlo otra vez? --", 0.05)
    sys.exit()

# ======================================
#              MONSTRUOS
# ======================================

def mostrar_susurrador():
    print(r"""
        .-.
       (o o)
       |  O  |
       |     |
      /|     |\
     /_|_____|_\
        /     \
       /_______\

        EL SUSURRADOR
""")

def mostrar_nino_pasillo():
    print(r"""
         _____
       /       \
      |  o     o  |
      |      ^      |
      |    \_____/   |
       \___________/
          /   |   \
         /_____|_____\
            /     \
           /_______\

        EL NIÑO DEL PASILLO
""")

def mostrar_muneca_rota():
    print(r"""
          /\
         /  \
        |  X    X  |
        |     ---     |
         \    _____    /
          \___________/
            /    |    \
           /_____|_____\
              /     \
             /_______\

        LA MUÑECA ROTA
""")

def mostrar_acechador():
    print(r"""
           _________
          /         \
         |   O     O   |
         |      \___/      |
          \______/  |  \______/
                 /  |  \
                /___|___\

             EL ACECHADOR
""")

def mostrar_sin_huesos():
    print(r"""
          ________
         /        \
        |   0     0   |
        |      _____      |
         \____/       \____/
          /    /         \    \
         /____/           \____\

           EL SIN HUESOS
""")

def mostrar_espejo():
    print(r"""
      ______________________
     |                      |
     |        ( 0 _ 0 )     |
     |                      |
     |      TE VES...       |
     |                      |
     |        (  X _ X )    |
     |                      |
     |______________________|

             EL ESPEJO
""")

# ======================================
#               INICIO
# ======================================

texto_lento("TU ÚLTIMO DÍA", 0.07)

nombre = input("¿Cómo te llamas?: ")
hp = 10
cordura = 10

# ======================================
#           PRIMERA DECISIÓN
# ======================================

texto_lento("\nDespiertas de una terrible pesadilla...")
texto_lento("Pero no estás en tu habitación.")
texto_lento("Algo no está bien.")
texto_lento("Frente a ti hay dos puertas.")

eleccion = int(input("Primera puerta (1) o Segunda puerta (2): "))

if eleccion == 2:
    cordura -= 2
    texto_lento("Está cerrada...")
    texto_lento("Sientes que algo te observa.")
else:
    texto_lento("La puerta se abre lentamente...")

# ======================================
#        EL SUSURRADOR
# ======================================

texto_lento("\nEstá completamente oscuro.")
mostrar_susurrador()

texto_lento("S -- No te muevas hasta que la luz vuelva... confía en mí. --")

accion = int(input("1) Quedarte quieto\n2) Correr\n"))

if accion == 1:
    texto_lento("Esperas...")
    texto_lento("Sientes una respiración detrás de ti.")
    fin_del_juego()
else:
    texto_lento("Corres sin mirar atrás.")
    texto_lento("Escuchas una risa susurrando tu nombre...")

# ======================================
#        EL NIÑO DEL PASILLO
# ======================================

texto_lento("\nUn niño llora al final del pasillo.")
mostrar_nino_pasillo()

accion = int(input("1) Quedarte quieto\n2) Caminar lento\n3) Correr hacia él\n"))

if accion == 1:
    texto_lento("El llanto se detiene.")
    texto_lento("Ahora está frente a ti.")
    fin_del_juego()
elif accion == 2:
    texto_lento("Inclina la cabeza.")
    texto_lento("Su boca se abre demasiado...")
    fin_del_juego()
else:
    texto_lento("Corres hacia él.")
    texto_lento("Desaparece en la oscuridad.")

# ======================================
#        LA MUÑECA ROTA
# ======================================

texto_lento("\nUna muñeca hermosa pero rota está de pie.")
mostrar_muneca_rota()

accion = int(input("1) Ignorarla\n2) Tomarla\n3) Mirarla fijamente\n"))

if accion == 3:
    texto_lento("La miras...")
    texto_lento("No puedes dejar de mirarla...")
    fin_del_juego()
elif accion == 2:
    texto_lento("Su cuello gira violentamente.")
    fin_del_juego()
else:
    texto_lento("Resistes su belleza.")

# ======================================
#          EL ACECHADOR
# ======================================

texto_lento("\nLas luces comienzan a parpadear.")
mostrar_acechador()

accion = int(input("1) Correr\n2) Moverte en la oscuridad\n3) Moverte cuando hay luz\n"))

if accion == 3:
    texto_lento("Te mueves solo cuando hay luz.")
    texto_lento("Sobrevives... por ahora.")
else:
    texto_lento("Las luces se apagan...")
    texto_lento("Sientes garras atravesándote.")
    fin_del_juego()

# ======================================
#          EL SIN HUESOS
# ======================================

texto_lento("\nAlgo se arrastra hacia ti.")
mostrar_sin_huesos()

accion = int(input("1) Mirarlo fijamente\n2) Apartar la mirada\n"))

if accion == 1:
    texto_lento("Mantienes contacto visual.")
    texto_lento("Retrocede lentamente.")
else:
    texto_lento("Apartas la mirada.")
    texto_lento("Sonríe.")
    fin_del_juego()

# ======================================
#             FINAL
# ======================================

texto_lento("\nEncuentras una llave.")
texto_lento("Abres la última puerta...")
mostrar_espejo()

texto_lento("Te ves a ti mismo.")
texto_lento("Pero no eres tú.")
texto_lento("Siempre fuiste el monstruo.")

fin_del_juego()