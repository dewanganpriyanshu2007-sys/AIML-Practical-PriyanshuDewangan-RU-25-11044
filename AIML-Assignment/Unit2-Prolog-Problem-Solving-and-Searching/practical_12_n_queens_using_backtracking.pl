# Practical 12: N-Queens using backtracking
% Run using SWI-Prolog. Query/example is in the comment below.
% Run/query: ?- queens(8, Qs). % column positions row by row

safe(_, []).
safe(Col, [Other|Rest]) :-
    length([Other|Rest], Distance),
    Col =\= Other,
    abs(Col-Other) =\= Distance,
    safe(Col,Rest).
queens(0, []).
queens(N, [Q|Rest]) :-
    N > 0, N1 is N-1,
    queens(N1,Rest),
    between(1,8,Q),
    safe(Q,Rest).
