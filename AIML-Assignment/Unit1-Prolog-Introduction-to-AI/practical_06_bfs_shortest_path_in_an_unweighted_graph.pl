# Practical 6: BFS shortest path in an unweighted graph
% Run using SWI-Prolog. Query/example is in the comment below.
% Run/query: ?- shortest_path(a,f,P). % one shortest path

edge(a,b). edge(a,c). edge(b,d). edge(c,e).
edge(d,f). edge(e,f).
connected(X,Y) :- edge(X,Y).
connected(X,Y) :- edge(Y,X).

bfs(Goal, [[Goal|Path]|_], [Goal|Path]).
bfs(Goal, [Path|Queue], Result) :-
    Path=[Node|_],
    findall([Next,Node|Path],
      (connected(Node,Next), \+ member(Next,Path)), NewPaths),
    append(Queue,NewPaths,NewQueue),
    bfs(Goal,NewQueue,Result).

shortest_path(Start,Goal,Path) :-
    bfs(Goal,[[Start]],Rev), reverse(Rev,Path).
