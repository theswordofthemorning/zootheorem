"""Independent exact forward checks for blocks.tex using the published table."""
from collections import Counter
from fractions import Fraction
from pathlib import Path
import re

def advance(x,d):
    w = 0
    for _ in range(d):
        odd = x & 1
        w += odd
        x = ((3*x+1) if odd else x)//2
    return x,w

def require(ok, detail):
    if not ok:
        raise ArithmeticError(detail)

def main():
    text = (Path(__file__).parent/"lean/CodexBTablaSiete.lean").read_text()
    data = [(int(d),int(b)) for d,b in re.findall(r"\((\d+),(\d+)\)",text)]
    P = 3**7
    require(len(data)==P,len(data))
    for i,(d,b) in enumerate(data):
        require(d<=18 and advance(3*b+2,d)==(3*i+2,7),i)
    hist = Counter(d for d,_ in data)
    cost = sum(d for d,_ in data)
    require(cost==30236,cost)
    mu = sum(Fraction(33,32)**d for d,_ in data)/P
    require(mu<=Fraction(23,15),mu)
    require(4*23**1597*32**22244<=15**1597*33**22244,"inverse tail")
    require(64*701**22400<=63*2**22400*351**11216*350**11184,"forward tails")
    require(2*63**45<64**45,"geometric series")
    print("Durations",*(hist[d] for d in range(7,19)))
    print("Total",cost,"moment",mu)
    for d in range(17):
        excess = weighted = 0
        for x in range(1<<d):
            y,w = advance(x,d)
            a = (y<<d)-3**w*x
            require(a>=0 and y<3**w,(x,d))
            excess += a
            weighted += 351**w * 350**(d-w)
        require(4*excess==d*4**d and weighted==701**d,d)
    print("Forward identities checked for 0 through 16")
    dates = []
    for x in (8,10,12,11):
        dates.append(next(i for i in range(11) if advance(x,i)[0]==1))
    require(dates==[3,5,7,10],dates)
    print("First arrivals of 8, 10, 12, 11",*dates)

if __name__ == "__main__":
    main()
