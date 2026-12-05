# Model Evaluation: The Curve, and What It Cannot Tell You

## Objective
I wanted to see how different evaluation metrics affect which classification model and threshold I would choose.

## Methodology
- Simulated 8,000 cases of a rare outcome and split them into training and test data.
- Compared logistic regression and a boosted-tree model using ROC and precision-recall curves.
- Used 500 paired bootstrap resamples to compare the models.
- Selected a threshold using training data and evaluated its cost on the test data.
- Compared both models across cost ratios from 2:1 to 50:1.
- Tested `roc_point()` to calculate the false positive and true positive rates.

## Key Findings
- There were 283 positive cases in the test set, giving a prevalence of 11.8%.
- Logistic regression had a ROC AUC of 0.8468 and average precision of 0.4651. The boosted model had an AUC of 0.8431.
- The AUC difference was about 0.0038. The bootstrap 95% interval was [-0.0020, 0.0094], so there was not enough evidence to say one model was better overall.
- At a 10:1 cost ratio, the selected threshold was 0.0905. The test cost per case was 0.4692, compared with 0.9437 at the default threshold of 0.5.
- The cheaper model changed depending on the cost ratio. At the selected threshold, the false positive rate was 0.296 and the true positive rate was 0.823.
- In the extension with nonlinear effects, the boosted model had an AUC of 0.9080 compared with 0.7130 for logistic regression.
