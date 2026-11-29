# Notebook 15 — Feature Engineering & Feature Selection

[![Open in Google Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/drive/1H5YUJZs-gdyz0k_B65MLcQ8s6An_YRL8?usp=sharing)

**Program:** Data Science & AI  
**Stage:** Machine Learning  
**Business Case:** AdventureWorks — Customer Purchase Prediction  
**Level:** Intermediate  
**Language:** English (B2)

---

## Overview

Raw data is not always in the best form for machine learning. Feature Engineering helps create or transform variables to represent useful patterns, while Feature Selection chooses a subset of available features for model training.

In this notebook, you will build a customer-level workflow to predict whether a customer will make another purchase within the next 30 days. You will engineer business-focused features, prepare the data with preprocessing pipelines, explore feature-selection methods, compare feature sets, and interpret model importance.

## Business Problem

AdventureWorks is an e-commerce business that sells electronics, home products, and accessories. The business team wants to identify customers who are likely to place another order within the next 30 days and prioritize retention campaigns.

Each row represents one customer snapshot.

| Element | Definition |
|---|---|
| Prediction date | October 1, 2026 |
| Observation window | Previous 90 days |
| Prediction window | Next 30 days |
| Unit of analysis | One customer snapshot |
| Target | `repeat_purchase_30d` |
| Business use | Prioritize relevant customer retention campaigns |

**Leakage warning:** Model features must use information available at the prediction date. Data from the future 30-day prediction window must not be used as model inputs.

## Learning Outcomes

By the end of this notebook, you will be able to:

- Explain features, targets, feature engineering, and feature selection.
- Create numerical, ratio, date-based, categorical, and interaction features.
- Apply binning and logarithmic transformations.
- Encode categorical variables and scale numerical features.
- Build preprocessing workflows with `ColumnTransformer` and `Pipeline`.
- Explain the difference between feature selection and feature extraction.
- Apply filter, wrapper, and embedded feature-selection approaches.
- Compare model performance using different feature sets.
- Interpret feature importance without treating it as causation.
- Avoid data leakage by fitting preprocessing and selection steps on training data only.

## Notebook Roadmap

| Section | Topic |
|---|---|
| 1 | Business problem and feature engineering workflow |
| 2 | Generate and inspect customer data |
| 3 | Feature engineering foundations |
| 4 | Build the modeling dataset |
| 5 | Preprocessing with pipelines |
| 6 | Feature selection |
| 7 | Evaluate feature sets |
| 8 | Feature importance and interpretation |
| 9 | Practical exercises |
| 10 | Final applied project |
| 11 | Summary and readiness checklist |

## Dataset

The notebook generates a synthetic dataset locally. No CSV file, download, or API key is required.

- **Customers:** 1,200
- **Source table:** 17 columns
- **Modeling feature matrix before preprocessing:** 22 features
- **Target:** `repeat_purchase_30d`
- **Positive target rate:** approximately 32.7%

### Source Features

| Feature | Description |
|---|---|
| `region` | Customer region |
| `customer_segment` | Consumer, Corporate, or Small Business |
| `preferred_category` | Preferred product category |
| `days_since_last_order` | Days since the last order |
| `orders_90d` | Orders in the previous 90 days |
| `avg_order_value` | Average order value |
| `total_spend_90d` | Total spending in the previous 90 days |
| `items_per_order` | Average items per order |
| `discount_rate` | Customer discount rate |
| `return_rate` | Customer return rate |
| `support_tickets_90d` | Support tickets in the previous 90 days |
| `website_sessions_30d` | Website sessions in the previous 30 days |
| `email_clicks_30d` | Email clicks in the previous 30 days |
| `signup_date` | Customer signup date |
| `last_order_date` | Last order date |
| `customer_id` | Customer identifier |
| `repeat_purchase_30d` | Target: purchase in the next 30 days |

## 1. Feature Engineering

Feature Engineering creates, transforms, or improves input variables so that they represent useful patterns in the data.

### Ratio and Behavior Features

The notebook creates:

| Feature | Meaning |
|---|---|
| `spend_per_order` | Spending divided by the number of orders |
| `sessions_per_order` | Website sessions relative to order count |
| `engagement_per_session` | Email clicks relative to website sessions |

Zero denominators are handled safely to avoid infinite or invalid values.

### Date-Based Features

| Feature | Meaning |
|---|---|
| `customer_tenure_days` | Days between signup and prediction date |
| `last_order_month` | Month of the last order |
| `last_order_dayofweek` | Day of the week of the last order |
| `last_order_is_weekend` | Binary weekend indicator |

In pandas, Monday is `0` and Sunday is `6`.

### Binning

`tenure_group` groups customer tenure into:

- `New`
- `Developing`
- `Established`

Binning may make patterns easier to explain, but it also removes numerical detail. Compare the grouped feature with the original variable.

### Log Transformation

`log_total_spend_90d` is created using:

```python
np.log1p(total_spend_90d)
```

This calculates \(\log(1+x)\), which is useful for non-negative data containing zeros and can reduce the influence of very large values.

### Interaction Features

| Feature | Formula |
|---|---|
| `orders_x_avg_value` | `orders_90d × avg_order_value` |
| `discount_x_orders` | `discount_rate × orders_90d` |

Interaction features combine variables to represent a business relationship that may not be captured by each feature individually.

### Reusable Feature Function

The notebook defines:

```python
create_customer_features(data)
```

The function receives a DataFrame and returns a copy with derived features. Reusable feature functions help keep training and scoring logic consistent.

## 2. Build the Modeling Dataset

The target is separated from the input features:

- `X` contains the input features.
- `y` contains `repeat_purchase_30d`.

The following columns are excluded from model inputs:

- `customer_id`
- `repeat_purchase_30d`
- `signup_date`
- `last_order_date`

The raw dates are used to create date-based features, then excluded from the model matrix.

### Train-Test Split

The notebook uses an 80/20 stratified split.

| Split | Rows | Positive rate |
|---|---:|---:|
| Training | 960 | 32.7% |
| Test | 240 | 32.5% |

Stratification preserves similar target proportions in both sets.

For real customer snapshots collected over time, a time-based split may be more appropriate. The notebook uses a random split because the synthetic dataset contains one snapshot per customer.

## 3. Preprocessing with Pipelines

A `ColumnTransformer` applies different preprocessing steps to numerical and categorical variables.

| Feature type | Steps |
|---|---|
| Numerical | Median imputation → StandardScaler |
| Categorical | Most-frequent imputation → OneHotEncoder |

The OneHotEncoder uses `handle_unknown="ignore"` to handle unseen categories.

### Train-Only Fitting

- `fit_transform()` is applied to training data.
- `transform()` is applied to test data.

The preprocessor learns medians, scaling values, and category levels from the training set only. This helps prevent data leakage.

The saved notebook output contains **32 transformed features**.

## 4. Feature Selection

Feature Selection chooses a subset of available input features. It may reduce complexity, memory use, training time, and improve interpretability. It does not guarantee better predictive performance.

### Three Main Families

| Family | Approach | Methods |
|---|---|---|
| Filter | Scores features using statistical measures | VarianceThreshold, Mutual Information, SelectKBest |
| Wrapper | Repeatedly trains a model and removes features | Recursive Feature Elimination (RFE) |
| Embedded | Selection or ranking occurs during model fitting | L1 regularization, tree-based importance |

### Filter — VarianceThreshold

Removes features whose variance is below a selected threshold. It does not use the target variable.

In the saved notebook run:

- Features before filtering: 32
- Features after filtering: 32
- Removed features: 0

### Filter — Mutual Information

`mutual_info_classif` estimates how much information each feature provides about the target. It can detect non-linear relationships.

Higher values indicate greater estimated statistical dependence. They do not prove causation.

### SelectKBest

`SelectKBest` selects the K highest-scoring features.

The notebook uses:

- Scoring function: Mutual Information
- `k = 15`

The selected features are fitted using training data only.

### Wrapper — Recursive Feature Elimination (RFE)

RFE repeatedly fits an estimator and removes the least important features until the requested number remains.

The notebook uses:

- Estimator: `RandomForestClassifier`
- `n_estimators = 120`
- `class_weight = "balanced"`
- Selected features: 12

RFE may be computationally expensive because the estimator is fitted multiple times.

### Compare Selection Methods

Mutual Information and RFE may select different features because they use different definitions of feature usefulness.

- Mutual Information estimates statistical dependence with the target.
- RFE evaluates features through a selected estimator.

There is no universal feature ranking that is best for every model and dataset.

## 5. Evaluate Different Feature Sets

The notebook compares the same Random Forest classifier using:

1. All features after preprocessing — 32 features.
2. Mutual Information top K — 15 features.
3. RFE selected features — 12 features.

The comparison includes:

- Accuracy
- Precision
- Recall
- F1-score
- ROC-AUC

**Interpretation:** Choose a feature set based on predictive performance, number of features, stability, interpretability, data collection cost, and availability at prediction time—not on one metric alone.

A smaller feature set may be preferable when performance is similar and the model is easier to maintain.

## 6. Feature Importance

Feature importance helps explain which inputs a fitted model relies on. It does not explain every individual prediction and does not establish causality.

### Permutation Importance

Permutation importance measures the decrease in a model's score after a feature is randomly shuffled.

The notebook uses:

- Final Random Forest model
- Test set for the final explanatory analysis
- Scoring: ROC-AUC
- Repeats: 8

A positive importance value means the model's ROC-AUC decreased after shuffling the feature. Values near zero suggest limited reliance in this evaluation. Negative values can occur because of sampling variation or noise.

### Correlated Features

When two features contain similar information, the model may use either one. Shuffling one feature may have a small effect because another feature provides similar information.

Remember:

- Importance is not causation.
- Correlated features can affect importance scores.
- Review business meaning and feature relationships.
- Confirm important findings on additional data when possible.

## Practical Exercises

### Exercise 1 — Create Business Features

Create:

- `support_tickets_per_order`
- `clicks_per_session`

Handle zero denominators safely and explain the business meaning of each feature.

### Exercise 2 — Inspect Preprocessing

- Count numerical and categorical source features.
- Identify one-hot encoded columns.
- Explain why one categorical feature can become several columns.
- Explain why training data uses `fit_transform` and test data uses `transform`.

### Exercise 3 — Compare Selection Strategies

Compare the top Mutual Information features with RFE-selected features.

- Identify shared features.
- Explain why methods may disagree.
- Discuss whether a low ranking is sufficient reason to remove a feature.

### Exercise 4 — Engineer a Customer Loyalty Feature

Create:

```python
loyalty_value_score = (
    orders_90d * avg_order_value
    / (1 + customer_tenure_days / 365)
)
```

Display its minimum, median, and maximum. Explain its potential value and one limitation.

The notebook describes this as a **teaching feature, not a validated business KPI**.

### Exercise 5 — Compare Different K Values

Test at least three values of K, such as:

```python
k_values = [5, 10, 15]
```

For each value:

1. Fit SelectKBest on training data only.
2. Transform training and test data.
3. Train the same model.
4. Record ROC-AUC and the number of selected features.
5. Compare the results.

For a production-quality workflow, use cross-validation on training data to select K. Keep the test set for final evaluation.

## Final Applied Project — Customer Purchase Prediction

### Business Brief

Build a reproducible feature engineering and feature selection workflow to identify customers likely to make another purchase within the next 30 days.

### Requirements

1. Identify the unit of analysis, prediction date, observation window, target, identifiers, and possible leakage fields.
2. Create at least four features, including:
   - A ratio feature.
   - A date-based feature.
   - A customer behavior feature.
   - An interaction or transformed feature.
3. Prepare numerical and categorical data using pipelines.
4. Apply at least two feature selection methods.
5. Compare all-feature and selected-feature models.
6. Evaluate with ROC-AUC, Precision, Recall, and F1-score.
7. Explain the results and provide a business recommendation.

### Deliverables

- Completed notebook.
- Feature dictionary.
- Model comparison table.
- Short business recommendation.

## Readiness Checklist

- [ ] Explain the difference between feature engineering and feature selection.
- [ ] Create ratio features and safely handle zero denominators.
- [ ] Derive date-based features.
- [ ] Apply binning and log transformations.
- [ ] Create interaction features.
- [ ] Build a reusable feature engineering function.
- [ ] Use `ColumnTransformer` and `Pipeline`.
- [ ] Fit preprocessing and feature selection on training data only.
- [ ] Apply Mutual Information and RFE.
- [ ] Compare feature sets using multiple metrics.
- [ ] Interpret permutation importance carefully.
- [ ] Identify potential data leakage.

## Key Takeaways

1. Feature engineering should be guided by the business problem and prediction time.
2. More features do not automatically produce a better model.
3. Every feature must be available when the prediction is made.
4. Pipelines make preprocessing repeatable and help reduce leakage.
5. Filter, wrapper, and embedded methods evaluate feature usefulness differently.
6. Feature selection must be evaluated empirically.
7. Feature importance does not prove causation.
8. Use cross-validation for model and feature-selection decisions, and reserve the test set for final evaluation.

## References

- [Scikit-learn — Feature Selection](https://scikit-learn.org/stable/modules/feature_selection.html)
- [Scikit-learn — ColumnTransformer](https://scikit-learn.org/stable/modules/generated/sklearn.compose.ColumnTransformer.html)
- [Scikit-learn — Pipeline and Composite Estimators](https://scikit-learn.org/stable/modules/compose.html)
- [Scikit-learn — Permutation Importance](https://scikit-learn.org/stable/modules/permutation_importance.html)
- [Pandas — Time Series and Date Functionality](https://pandas.pydata.org/docs/user_guide/timeseries.html)

---

**End of Notebook 15 — Feature Engineering & Feature Selection**
