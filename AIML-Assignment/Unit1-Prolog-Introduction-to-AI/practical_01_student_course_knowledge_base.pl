# Practical 1: Student-course knowledge base
% Run using SWI-Prolog. Query/example is in the comment below.
% Run/query: ?- takes_course(amit, ai).  % true
% ?- enrolled(riya, C).       % C = ai

student(amit).
student(riya).
student(neha).
course(ai).
course(dsa).
enrolled(amit, ai).
enrolled(amit, dsa).
enrolled(riya, ai).

takes_course(Student, Course) :- enrolled(Student, Course).
has_any_course(Student) :- enrolled(Student, _).
