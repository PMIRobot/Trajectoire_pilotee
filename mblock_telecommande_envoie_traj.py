import event, time, cyberpi, socket

# Configuration WiFi et serveur
cyberpi.wifi.connect(" ", " ") #cyberpi.wifi.connect("Nom du réseau", "Mot de Passe") 
SERVER_IP = " "  # Addresse IP
SERVER_PORT = 5000

# Création et connexion du socket TCP
sock = socket.socket()
sock.connect((SERVER_IP, SERVER_PORT))

@event.start
def on_start():
    # Connexion au même WiFi que la voiture (mBot2)
    # Assurez-vous que le nom et le mot de passe sont corrects
    cyberpi.console.set_font(12)
    cyberpi.console.println("Controller Ready")
    cyberpi.console.println("Use Joystick...")

    while True:
        # Détection des directions du Joystick et envoi des commandes
        # Valeurs envoyées : 1=Avancer, 2=Reculer, 3=Gauche, 4=Droite, 0=Stop

        # Commande Avancer
        if cyberpi.controller.is_press('up'):
            #cyberpi.console.println("Action: Forward")
            cyberpi.mesh_broadcast.set("message", 1)
            msg = "Forward\n"
            sock.send(msg.encode())

        # Commande Reculer
        elif cyberpi.controller.is_press('down'):
            #cyberpi.console.println("Action: Backward")
            cyberpi.mesh_broadcast.set("message", 2)
            msg = "Backward\n"
            sock.send(msg.encode())

        # Commande Tourner à gauche
        elif cyberpi.controller.is_press('left'):
            #cyberpi.console.println("Action: Left")
            cyberpi.mesh_broadcast.set("message", 3)
            msg = "Left\n"
            sock.send(msg.encode())

        # Commande Tourner à droite
        elif cyberpi.controller.is_press('right'):
            #cyberpi.console.println("Action: Right")
            cyberpi.mesh_broadcast.set("message", 4)
            msg = "Right\n"
            sock.send(msg.encode())

        # Arrêt du robot si aucune touche n'est pressée
        else:
            cyberpi.mesh_broadcast.set("message", 0)

        # Petite pause pour éviter de surcharger le processeur
        time.sleep(0.1)