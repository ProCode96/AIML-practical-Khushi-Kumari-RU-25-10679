"""Exp 18: Prior, conditional and posterior probability using Bayes' theorem."""
def bayes(prior, likelihood, false_positive):
    evidence=likelihood*prior + false_positive*(1-prior)
    return likelihood*prior/evidence
if __name__ == "__main__":
    prior=.01; sensitivity=.95; false_positive=.05
    print("P(positive|disease) =",sensitivity)
    print("P(disease|positive) =",round(bayes(prior,sensitivity,false_positive),4))
