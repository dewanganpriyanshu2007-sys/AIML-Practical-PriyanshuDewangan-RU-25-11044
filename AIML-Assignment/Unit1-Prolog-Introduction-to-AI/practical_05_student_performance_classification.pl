# Practical 5: Student performance classification
% Run using SWI-Prolog. Query/example is in the comment below.
% Run/query: ?- performance(amit,X). % topper
% ?- performance(neha,X). % fail

marks(amit,88).
marks(riya,65).
marks(neha,32).

performance(S,topper) :- marks(S,M), M >= 80.
performance(S,average) :- marks(S,M), M >= 40, M < 80.
performance(S,fail) :- marks(S,M), M < 40.
