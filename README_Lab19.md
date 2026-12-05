# Lab 19: Tree-Based Models — Random Forests

## Objective
Compare decision trees and random forests with linear models and see which features matter most for predicting house values.

## Method
- Used the California Housing dataset and split it into 80% training and 20% test data.
- Compared a single decision tree, OLS, Ridge regression and a random forest using RMSE and R².
- Compared MDI and permutation feature importance on the fitted forest.
- Used three-fold cross-validation to tune tree depth and the number of features considered at each split.
- Tested two example versions of a feature-importance chart function against the lab's reference calculation and a separate decision tree.
- Compared a random forest classifier with logistic regression in the optional extension.

## Key findings
- The single tree had a test R² of 0.6221, compared with 0.5758 for Ridge and 0.8051 for the random forest.
- The single tree overfit the training data. The forest performed much better on new data.
- Median income was the most important feature. Latitude had an MDI importance of 0.0889 but a permutation importance of 0.4439. These two measures are on different scales.
- The best forest used 100 trees, unlimited depth and max_features=0.5. Its test R² was 0.8090.
- Both example chart functions matched the reference importances and the separate tree without fitting any new forests. The final chart matched the table.
- In the extension, the forest classifier had an AUC of 0.9609, compared with 0.9082 for logistic regression.

## Reproducing the notebook
The local run used the supplied California Housing CSV and scikit-learn 1.8.0. The notebook can also fetch the dataset directly. Results may differ slightly from the course's scikit-learn 1.9 reference. The example prompt checks are executed; the student-authored prompt conversation is a separate rubric requirement.
