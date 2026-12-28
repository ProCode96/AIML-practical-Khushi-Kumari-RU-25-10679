# Unit 5 – Advanced ML Concepts, Applications and Ethics

## 13. Perceptron AND gate; neural architecture matching
For AND, use inputs x1,x2 ∈ {0,1}, weights w1=w2=1, bias b=-1.5 and step activation `y=1 if z>=0 else 0`, where `z=x1+x2-1.5`. Outputs: (0,0)→0; (0,1)→0; (1,0)→0; (1,1)→1.
- CNN: image tasks (spatial/local visual patterns).
- RNN: sequential data such as speech/time series.
- Transformer: language/text and many multimodal tasks; uses attention.

## 14. Bagging vs boosting
Choose bagging when the goal is to reduce variance and stabilize high-variance learners; models train independently on bootstrap samples and predictions are aggregated (e.g. Random Forest). Choose boosting when the goal is to reduce systematic errors by sequentially focusing on previous errors (e.g. Gradient Boosting, AdaBoost). Boosting can be more sensitive to noise and requires careful tuning.

## 15. Facial recognition ethics
Issue: demographic performance differences can cause unequal false matches and disproportionately harm some groups. Mitigation: evaluate with representative, consented datasets and report subgroup error rates; require human review for consequential decisions, provide an appeal process, minimize data retention, and conduct independent audits. Avoid using face matching as the sole basis for high-impact decisions.
