"""Exp 19: Burglary-alarm Bayesian network joint probability example."""
P_B=.001; P_E=.002
P_A={ (True,True):.95,(True,False):.94,(False,True):.29,(False,False):.001 }
def joint(b,e,a):
    p=(P_B if b else 1-P_B)*(P_E if e else 1-P_E)
    pa=P_A[(b,e)]
    return p*(pa if a else 1-pa)
if __name__ == "__main__":
    print("P(Burglary, Earthquake, Alarm) =",joint(True,False,True))
    print("P(no burglary, no earthquake, no alarm) =",joint(False,False,False))
