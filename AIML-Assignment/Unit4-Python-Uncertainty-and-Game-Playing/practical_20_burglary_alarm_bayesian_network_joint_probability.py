# Practical 20: Burglary-alarm Bayesian network joint probability
# Run using Python 3.
# Practical 21: Confidence-factor reasoning

# Joint P(B,E,A,J,M) for a chosen assignment.
P_B = {True: 0.001, False: 0.999}
P_E = {True: 0.002, False: 0.998}
# P(A=True | B,E)
P_A = {(True,True):.95, (True,False):.94,
       (False,True):.29, (False,False):.001}
# P(J=True | A), P(M=True | A)
P_J = {True:.90, False:.05}
P_M = {True:.70, False:.01}

def joint(b,e,a,j,m):
    p = P_B[b]*P_E[e]
    pa = P_A[(b,e)]
    p *= pa if a else 1-pa
    pj, pm = P_J[a], P_M[a]
    p *= (pj if j else 1-pj) * (pm if m else 1-pm)
    return p

print("P(B,E,A,J,M) =", joint(True,False,True,True,False))
