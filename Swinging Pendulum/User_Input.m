% Control Project Part D
clc
clear
close

%% ODE function and parameters
M = 0.5 ; % kg
m = 0.2 ; % kg 
b = 0.1 ; % N/m/s
L = 0.3 ; % m 
I = 0.006 ; % k m^2 
g = 9.81 ; % m*kg/s^2


%%  Solving 
set(0,'DefaultAxesFontSize',16,'DefaultTextFontSize',16,...
    'DefaultAxesFontName','Times','DefaultTextFontName','Times',...
    'DefaultAxesFontWeight','bold','DefaultTextFontWeight','bold',...
    'DefaultLineLineWidth',3,'DefaultLineMarkerSize',3,...
    'DefaultFigureColor','w','DefaultFigurePosition',[100 100 0.4*[1200 800]]);

% define input forces
t = 0:0.01:5 ; 
w = zeros([length(t),1]);
index1 = find(t ==1) ; 
index2 = find(t == 1.1) ; 
w(index1:index2) = 10 ; 
% w = 10*sin(2*pi*t) ; 



figure;
plot(t,w); 
title("Plot of Second Order System: Input Force")
xlabel("Time (s)") ;
ylabel("Force (N)") 


intAng = 3.2 ; % initial angle

% PID values
Kp = 32 ; 
Ki = 89.1365 ; 
Kd = 2.872 ; 
% Kp = 20 ; 
% Ki = 0 ; 
% Kd = 0 ; 


% Call the pendulum simulation function
[tout2, yout, theta] = pendulumSim(t, w, intAng, Kp, Ki, Kd);

hold on % Plot everything
figure ; 
plot(tout2,yout) 
title("Plot of Second Order System: Cart Position")
xlabel("Time (s)") ;
ylabel("Position (m)") 

figure ; 
plot(tout2, theta) 
title("Plot of Second Order System: Pendulum Angle")
xlabel("Time (s)") ;
ylabel("Angle") 





%% Animate
penPos = [L*cos(theta - pi/2), L*sin(theta - pi/2), theta] ; 

% Define initial box position and size
x1 = 0; y1 = 0; width1 = 0.15; height1 = 0.15; ; width2 = 0.1 ; height2 = width2 ; 
x2 = 0 ; y2 = 0 ; 

figure;
hold on;
axis equal;

axi = 3 ; 
xlim([-axi axi]); ylim([-axi axi]);

% Create the patch object
hBox = patch([x1 x1+width1 x1+width1 x1], [y1 y1 y1+height1 y1+height1], 'r', 'FaceAlpha', 0.5);
hPen = line([x1, x2], [y1, y2], 'Color', 'blue', 'LineWidth', 4)  ; 

k = 1;
% Animate movement

v = 3;  % optimizes the animation by reducing the amount of data points

for j = 1:length(yout)/v
    x1 = yout(v*k, 1); % Update x position
    x2 = penPos(v*k,1) + yout(v*k, 1) ; 
    y2 = penPos(v*k,2) ;

    set(hBox, 'XData', [x1-width1/2 x1+width1/2 x1+width1/2 x1-width1/2], 'YData', [y1-height1/2 y1-height1/2 y1+height1/2 y1+height1/2]);
    set(hPen, 'XData', [x1 x2], 'YData', [y1 y2]);

    drawnow;

   pause(0.005); % Control animation speed
    k = k+1 ; 
end   