"""Independent arithmetic checks for the two local notes. Python 3.8+."""
from itertools import combinations, combinations_with_replacement
from math import comb

def check(condition):
    if not condition:
        raise ValueError("Certificate check failed")

def bajnok():
    n, m = 444, 19
    B = (0, 1, 2, 5, 6, 8, 9)
    A = {37*b for b in B} | {1+37*i for i in range(12)}
    check(len(A) == m and min(A) >= 0 and max(A) < n)
    costs = {d: d*(2*((m+d-1)//d)-1) for d in range(1,n+1) if n % d == 0}
    check(m%2 == 1 and n%(2*m-2) != 0 and min(costs.values()) == 36)
    prediction = min(min(costs.values()),2*m-3)
    S = {(a+b)%n for a,b in combinations(A,2)}
    T = {(a+b)%n for a,b in combinations_with_replacement(A,2)}
    check({(a+b)%12 for a,b in combinations(B,2)} == set(range(12))-{0,4})
    check(T-S == {0,148} and len(S) == 34 < prediction == 35)
    print("Bajnok, Conjecture 9")
    print("A =", sorted(A))
    print("Divisor costs", costs)
    print("Pairs",comb(m,2),"restricted sums",len(S),"prediction",prediction)

def sadhu():
    m,n = 16,57
    triples = list(combinations(range(m),3))
    blocks = {tuple(sorted((x,y,z,x^y^z))) for x,y,z in triples}
    cover = [triple for block in blocks for triple in combinations(block,3)]
    check(all(len(set(b)) == 4 for b in blocks))
    check(sorted(cover) == triples and len(blocks) == 140)
    c = len(blocks)-n
    check(1 <= c and 5*c <= 3*len(blocks) and c%3 == 2 and comb(m-1,2)%3 == 0)
    prediction = 4*n+(2*c)//3-1
    slack = []
    for k in range(m+1):
        p = comb(k,2)*(max(0,k-2)//3)
        slack.append(260+5*comb(k,3)+4*p-70*k)
    check(min(slack) >= 0)
    cap = comb(m,2)*((m-2)//3)
    bound = (260*n+5*comb(m,3)+4*cap)//70
    check(bound == 279 < prediction == 282)
    print("Sadhu, Conjecture 9.1 (v2)")
    print("Blocks",len(blocks),"triples",len(triples),"c",c)
    print("Column slacks",slack)
    print("Upper bound",bound,"prediction",prediction)

if __name__ == "__main__":
    bajnok()
    sadhu()
