function [tout2, yout, theta ] = pendulumSim(tin, w, intAng, Kp, Ki, Kd) 
u = 0; % controler output
x = [0, 0, intAng , 0] ; % position  
r = pi ; % reference value 

% time limits
dt = tin(2) - tin(1);
ti = tin(1) ; 
tf = tin(end); 
t = [ti] ;

N = length(ti:dt:tf) ; 

errv = [0] ; % initialize PID values
errvi = [0]; 
errvd = [0]; 

uv = [0] ; % history of error 

 

for k = 1:N % begin loop
    t1 = tin(k) ; 
    t2 = tin(k) + dt  ; % time step
    [tout, xout]  = ode45(@fun, [t1, t2]', x(end, :)', [], w(k) + u ) ; % invoke the function

    t = [t ; tout(end)] ; % update time and position values
    x = [ x ; xout(end,:)  ] ; 
    
   % make the error calculations for PID
   err = r - x(k,3)  ; % error
   errd = (err - errv(end))/dt  ;% error derivative
   erri = errvi(end) + (err+errv(end))/2 * dt ; 

    % Update PID history
   errv = [errv ; err] ;
   errvi = [errvi ; erri] ; 
   errvd = [errvd ; errd] ; 
    
   % Update system input 
    u = Kp*err + Ki*erri + Kd*errd ;
   
    uv = [uv ; u]; 

    
end
tout2 = t ; 
yout = x(:,1) ;
theta = x(:,3) ;


end