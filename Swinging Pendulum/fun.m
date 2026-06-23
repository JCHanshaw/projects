function ydot = fun(t,y, f) 
    M = 0.5 ; % kg
    m = 0.2 ; % kg 
    b = 0.1 ; % N/m/s
    L = 0.3 ; % m 
    I = 0.006 ; % k m^2 
    g = 9.81 ; % m*kg/s^2


    ydot = zeros([4,1]) ; 
    ydot(1) = y(2); % velocity
    ydot(3) = y(4) ;% angular velocity
    ydot(2) = (-b*y(2) + (m^2 * L^2 * g* sin(y(3))*cos(y(3)))/(I+m*L^2) + (m*L*y(4)^2*sin(y(3))) + f)/((M+m ) - (m^2*L^2*cos(y(1))^2)/(I + m*L^2)) ; 
    ydot(4) = (-(m*L*cos(y(3)))*(ydot(2)) - m*g*L*sin(y(3)))/(I^2 + m*L^2); % acceleration; % angular acceleration

end
