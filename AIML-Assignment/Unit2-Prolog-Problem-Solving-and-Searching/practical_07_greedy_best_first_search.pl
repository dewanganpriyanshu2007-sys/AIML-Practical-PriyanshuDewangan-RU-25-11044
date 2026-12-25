# Practical 7: Greedy Best-First Search
% Run using SWI-Prolog. Query/example is in the comment below.
% Run/query: ?- greedy(a,g,P).

edge(a,b). edge(a,c). edge(b,d). edge(c,e). edge(d,g). edge(e,g).
heuristic(a,6). heuristic(b,4). heuristic(c,2).
heuristic(d,3). heuristic(e,1). heuristic(g,0).

greedy(Start,Goal,Path) :- greedy_visit(Start,Goal,[Start],Rev), reverse(Rev,Path).
greedy_visit(Goal,Goal,P,P).
greedy_visit(Node,Goal,Visited,Path) :-
    findall(H-Next,(edge(Node,Next), \+ member(Next,Visited),
                    heuristic(Next,H)),Options),
    keysort(Options,[_-Best|_]),
    greedy_visit(Best,Goal,[Best|Visited],Path).
