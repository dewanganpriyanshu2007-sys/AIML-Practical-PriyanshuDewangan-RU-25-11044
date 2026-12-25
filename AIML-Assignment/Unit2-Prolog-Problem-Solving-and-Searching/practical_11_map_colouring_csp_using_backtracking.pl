# Practical 11: Map colouring CSP using backtracking
% Run using SWI-Prolog. Query/example is in the comment below.
% Run/query: ?- colour_map(M).

color(red). color(green). color(blue).
adjacent(a,b). adjacent(a,c). adjacent(b,c). adjacent(b,d). adjacent(c,d).
different(A,CA,B,CB) :-
    (adjacent(A,B); adjacent(B,A)), CA \= CB.
different(A,CA,B,CB) :-
    \+ adjacent(A,B), \+ adjacent(B,A).
valid([]).
valid([node(A,CA)|T]) :-
    forall(member(node(B,CB),T), different(A,CA,B,CB)),
    valid(T).
colour_map([node(a,A),node(b,B),node(c,C),node(d,D)]) :-
    color(A),color(B),color(C),color(D),
    valid([node(a,A),node(b,B),node(c,C),node(d,D)]).
