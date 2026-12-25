# Practical 9: Hill climbing
% Run using SWI-Prolog. Query/example is in the comment below.
% Run/query: ?- hill(0,B). % B = 5

% Maximize f(X)=-(X-5)^2+25 over integer X from 0 to 10.
value(X,V) :- V is -((X-5)*(X-5))+25.
neighbors(X,[L,R]) :- L is max(0,X-1), R is min(10,X+1).
hill(X,Best) :-
    value(X,V), neighbors(X,Ns),
    findall(V2-Y,(member(Y,Ns),value(Y,V2)),Pairs),
    keysort(Pairs,Sorted), reverse(Sorted,[_-Next|_]),
    value(Next,NV),
    (NV > V -> hill(Next,Best) ; Best=X).
