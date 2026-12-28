# Unit 4 – Fundamentals of Machine Learning

## 10. Learning type and preprocessing
- Predict house price from labelled past sales: supervised regression.
- Group customers by purchase behaviour without labels: unsupervised clustering.
- Train a game agent with rewards for wins: reinforcement learning.
- Detect spam from emails labelled spam/not spam: supervised classification.

Typical preprocessing for a dirty dataset: inspect schema; remove duplicates; correct data types; handle missing values; detect and treat outliers appropriately; standardize category labels; encode categorical features; scale numerical features when needed; split train/test before fitting preprocessing; document transformations.

## 11. Confusion matrix metrics
Example: TP=40, TN=50, FP=5, FN=5. Total=100.
- Accuracy = (TP+TN)/total = 90/100 = 90%.
- Precision = TP/(TP+FP) = 40/45 = 88.89%.
- Recall = TP/(TP+FN) = 40/45 = 88.89%.
- F1 = 2PR/(P+R) = 88.89%.

## 12. Learning curves
- Overfitting: training error low, validation error high; large persistent gap.
- Underfitting: both training and validation errors high and close.
- Good fit: both errors low and close, with validation performance stable.
A learning curve usually plots model performance against training-set size or epochs; interpret the gap and the absolute error together.
