# Practical 3: List operations
% Run using SWI-Prolog. Query/example is in the comment below.
% Run/query: ?- append_list([1,2],[3,4],R). % [1,2,3,4]
% ?- reverse_list([a,b,c],R).   % [c,b,a]
% ?- member_of(2,[1,2,3]).       % true

append_list([], L, L).
append_list([H|T], L, [H|R]) :- append_list(T,L,R).

reverse_list([], []).
reverse_list([H|T], R) :- reverse_list(T,RT), append_list(RT,[H],R).

member_of(X,[X|_]).
member_of(X,[_|T]) :- member_of(X,T).

list_length([],0).
list_length([_|T],N) :- list_length(T,N1), N is N1+1.
