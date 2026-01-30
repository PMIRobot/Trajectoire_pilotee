import event, time, cyberpi, mbot2

@event.start
def on_start():
    # Connexion WiFi 
    # Connexion au même réseau que le contrôleur
    cyberpi.wifi.connect(" ", " ") # cyberpi.wifi.connect("Nom du réseau", "mot de passe")
    
    # Initialisation de l'affichage
    cyberpi.console.set_font(12)
    cyberpi.console.println("Status: Waiting for signal...")
    cyberpi.led.on(255, 0, 0) # LED rouge pour indiquer l'attente

@cyberpi.event.mesh_broadcast("message")
def on_mesh_broadcast():
    # Réception du message de commande
    msg = cyberpi.mesh_broadcast.get("message")
    
    # Traitement des commandes 
    # Vérification pour entier et chaîne pour plus de sécurité
    
    # Commande Avancer (1)
    if msg == 1 or msg == "1":
        mbot2.forward(50)
        cyberpi.led.on(0, 255, 0) # LED verte pour avancer
        
    # Commande Reculer (2)    
    elif msg == 2 or msg == "2":
        mbot2.backward(50)
        cyberpi.led.on(255, 0, 0) # LED rouge pour reculer

    # Commande Tourner à gauche (3)    
    elif msg == 3 or msg == "3":
        mbot2.turn_left(50)
        cyberpi.led.on(255, 255, 0) # LED jaune pour tourner

    # Commande Tourner à droite (4)    
    elif msg == 4 or msg == "4":
        mbot2.turn_right(50)
        cyberpi.led.on(255, 255, 0) # LED jaune pour tourner

    # Arrêt du robot (0 ou autre valeur)     
    else:
        mbot2.EM_stop("ALL")
        cyberpi.led.on(0, 0, 255) # LED bleue pour arrêt