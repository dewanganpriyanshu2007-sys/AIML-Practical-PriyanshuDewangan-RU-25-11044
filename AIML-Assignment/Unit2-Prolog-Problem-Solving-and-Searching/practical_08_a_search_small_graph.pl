# Practical 8: A* search (small graph)
% Run using SWI-Prolog. Query/example is in the comment below.
% Run/query: ?- astar(a,g,P,C).

edge(a,b,1). edge(a,c,4). edge(b,d,2).
edge(c,d,1). edge(d,g,3).
h(a,4). h(b,3). h(c,2). h(d,2). h(g,0).

astar(Start,Goal,Path,Cost) :-
    astar_loop([[0,0,Start,[Start]]],Goal,Path,Cost).
astar_loop([[F,G,Goal,P]|_],Goal,P,G).
astar_loop([[_,G,N,P]|Rest],Goal,Path,Cost) :-
    findall([F2,G2,X,[X|P]],
      (edge(N,X,C), \+ member(X,P), G2 is G+C,
       h(X,H), F2 is G2+H), Children),
    append(Rest,Children,All), sort(All,Sorted),
    astar_loop(Sorted,Goal,Path,Cost).
