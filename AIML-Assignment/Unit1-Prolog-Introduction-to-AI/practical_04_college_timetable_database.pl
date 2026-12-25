# Practical 4: College timetable database
% Run using SWI-Prolog. Query/example is in the comment below.
% Run/query: ?- faculty_room(rahul,R).

teaches(rahul, ai).
teaches(meena, dsa).
teaches(rahul, python).
classroom(ai, C101).
classroom(dsa, C102).
classroom(python, Lab1).
period(ai, monday, 1).
period(dsa, tuesday, 2).
period(python, wednesday, 3).

faculty_subject(F,S) :- teaches(F,S).
subject_room(S,R) :- classroom(S,R).
faculty_room(F,R) :- teaches(F,S), classroom(S,R).
subject_schedule(S,D,P) :- period(S,D,P).
