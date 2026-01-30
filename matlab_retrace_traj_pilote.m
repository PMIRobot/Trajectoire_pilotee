clear all; close all; clc;

% Configuration Réseau
port = 5000; 
adresseIP = "0.0.0.0"; % "0.0.0.0" écoute sur toutes les interfaces

% Paramètres du Robot (A calibrer ) 
dt = 0.01;         % Intervalle de temps 
v_lin = 157;       % Gain Vitesse linéaire estimée (unités arbitraires) pour puissance x
v_ang = 27;        % Gain Vitesse de rotation estimée  pour puissance x

%  Initialisation de la position 
x = 0;
y = 0;
theta = 0; % 0 radians 

% Préparation du Graphique
figure('Name', 'Trajectoire du mBot2 en Temps Réel', 'Color', 'w');
axis equal; grid on; hold on;
xlabel('X (cm)'); ylabel('Y (cm)');
title('Trajectoire reconstruite');
xlim([-50 50]); ylim([-50 50]); % Zoom initial

% Création de la ligne animée (trajectoire)
hTraj = animatedline('Color', 'b', 'LineWidth', 2);
% Création du marqueur pour le robot (un point rouge ou une flèche)
hRobot = plot(x, y, 'ro', 'MarkerSize', 8, 'MarkerFaceColor', 'r');
% Création d'une flèche pour la direction (quiver)
hDir = quiver(x, y, cos(theta), sin(theta), 0.5, 'k', 'LineWidth', 2, 'MaxHeadSize', 2);

disp(['Création du serveur sur le port ' num2str(port) '...']);

try
    server = tcpserver(adresseIP, port);
    configureTerminator(server, "LF"); 
    
    disp('Serveur prêt. En attente de données...');
    
    while true
        % Si on a reçu des données
        if server.Connected && server.NumBytesAvailable > 0
            
            % Lecture du message
            rawMsg = readline(server);
            msg = strtrim(string(rawMsg));
            
            if strlength(msg) > 0
                % Calcul Cinématique 
                % On met à jour x, y ou theta selon l'ordre reçu
                
                moving = false; % Pour savoir si on doit redessiner
                
                if msg == "Forward"
                    x = x + v_lin * cos(theta) * dt;
                    y = y + v_lin * sin(theta) * dt;
                    moving = true;
                    
                elseif msg == "Backward"
                    x = x - v_lin * cos(theta) * dt;
                    y = y - v_lin * sin(theta) * dt;
                    moving = true;
                    
                elseif msg == "Left"
                    % Tourne sur place vers la gauche
                    theta = theta + v_ang * dt;
                    moving = true;
                    
                elseif msg == "Right"
                    % Tourne sur place vers la droite
                    theta = theta - v_ang * dt;
                    moving = true;
                end
                
                % Mise à jour Graphique 
                if moving
                    % Ajouter le point à la ligne
                    addpoints(hTraj, x, y);
                    
                    % Mettre à jour la position du "robot" (point rouge)
                    set(hRobot, 'XData', x, 'YData', y);
                    
                    % Mettre à jour la flèche de direction
                    set(hDir, 'XData', x, 'YData', y, 'UData', cos(theta)*5, 'VData', sin(theta)*5); % *5 pour la taille visuelle
                    
                    % Suivre le robot avec la caméra (optionnel, ajuste les axes)
                    % axis([x-100 x+100 y-100 y+100]); 
                    
                    drawnow limitrate; % Force le dessin
                end
                
                fprintf('Cmd: %s | X: %.2f | Y: %.2f | Th: %.2f\n', msg, x, y, theta);
            end
        end
        
        
        %  micro pause aide l'interface graphique
        pause(0.001);
    end
    
catch ME
    disp('Arrêt du programme.');
    disp(ME.message);
    clear server;
end