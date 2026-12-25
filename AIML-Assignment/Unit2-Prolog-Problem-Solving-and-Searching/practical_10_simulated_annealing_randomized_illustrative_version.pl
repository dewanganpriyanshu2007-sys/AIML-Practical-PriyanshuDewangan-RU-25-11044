# Practical 10: Simulated annealing (randomized illustrative version)
% Run using SWI-Prolog. Query/example is in the comment below.
% Run/query: ?- anneal(0,10,B). % stochastic; usually approaches 5

% Uses SWI-Prolog random_between/3.
value(X,V) :- V is -((X-5)*(X-5))+25.
anneal(X,0,X) :- !.
anneal(X,T,Best) :-
    random_between(-1,1,D), Y is max(0,min(10,X+D)),
    value(X,VX), value(Y,VY),
    ( VY >= VX -> Next=Y
    ; P is exp((VY-VX)/T), random(R),
      (R < P -> Next=Y ; Next=X) ),
    T1 is T*0.90,
    anneal(Next,T1,Best).
