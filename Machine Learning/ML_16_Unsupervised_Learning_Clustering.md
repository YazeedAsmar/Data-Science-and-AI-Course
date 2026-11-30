# Notebook 16 — Unsupervised Learning & Clustering

[![Open in Google Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/drive/1ZocozMv4E0YOefiyvLGbDc4b8SPqCUBg?usp=sharing)

**Program:** Data Science & AI  
**Stage:** Machine Learning  
**Business Case:** AdventureWorks — Customer Segmentation  
**Level:** Beginner to Intermediate  
**Estimated Teaching Time:** 5–6 hours  
**Environment:** Python 3 · Google Colab / Jupyter

---

## Overview

Unsupervised Learning is used when data does not contain a target variable that the model must predict. Instead, algorithms search for patterns, structure, or groups within the input data.

In this notebook, you will use clustering to explore customer purchasing behavior and create customer segments for AdventureWorks. You will prepare the data, scale the features, build clustering models, evaluate the results, profile the clusters, and translate the findings into business recommendations.

## Business Scenario

AdventureWorks wants to better understand its customers based on their purchasing behavior. The business does not have predefined customer segment labels.

The analytics team will use clustering to discover groups of customers with similar behavioral patterns. The resulting segments may help the marketing and customer experience teams design more relevant campaigns.

**Unit of analysis:** One row represents one customer. The model groups customers—not individual orders.

## Learning Outcomes

By the end of this notebook, you will be able to:

- Explain unsupervised learning and how it differs from supervised learning.
- Prepare customer data for clustering without using a target label.
- Explain why feature selection and feature scaling matter.
- Apply K-Means and interpret its cluster centers.
- Select a reasonable number of clusters using the Elbow Method and Silhouette Score.
- Profile clusters using the original feature values.
- Visualize clusters using PCA and explain the limitations of a 2D projection.
- Understand the basic concepts of hierarchical clustering and DBSCAN.
- Evaluate clustering using internal metrics.
- Recognize common clustering risks, including outliers, unstable results, and weak business interpretations.

## Notebook Roadmap

| Section | Topic |
|---|---|
| 1 | Unsupervised Learning: The Core Idea |
| 2 | Create a Reproducible Customer Dataset |
| 3 | Explore Features Before Clustering |
| 4 | Why Feature Scaling Matters |
| 5 | K-Means Clustering |
| 6 | Choosing the Number of Clusters |
| 7 | Profile and Interpret the Clusters |
| 8 | Visualize Clusters with PCA |
| 9 | Hierarchical Clustering |
| 10 | DBSCAN: Density-Based Clustering |
| 11 | Evaluate Clustering Results Carefully |
| 12 | Mini Project — Customer Segmentation |
| 13 | Knowledge Check |
| 14 | Readiness Checklist |

## Dataset

The notebook creates a synthetic customer dataset in Python. No external CSV file or download is required.

- **Number of customers:** 600
- **Number of columns:** 7
- **Missing values:** None in the generated dataset
- **Random seed:** 42
- **Target variable:** None — this is an unsupervised learning task.

### Features

| Feature | Description |
|---|---|
| `customer_id` | Customer identifier; excluded from clustering |
| `annual_spend` | Total customer spending during the analysis period |
| `orders_per_year` | Number of orders in a year |
| `avg_order_value` | Average monetary value per order |
| `days_since_last_order` | Recency of the customer's last purchase |
| `product_categories` | Number of distinct product categories purchased |
| `discount_rate` | Average discount share applied to purchases |

The data is synthetic and designed for teaching. It does not represent actual AdventureWorks customer records.

## 1. Unsupervised Learning

### Supervised vs. Unsupervised Learning

| Supervised Learning | Unsupervised Learning |
|---|---|
| Uses a target variable | Does not use a target variable |
| Learns to predict an outcome | Searches for patterns or structure |
| Examples: regression and classification | Examples: clustering and dimensionality reduction |

### Business Use Cases

- Customer segmentation based on purchase behavior.
- Grouping products with similar sales patterns.
- Finding unusual transactions for further investigation.
- Grouping stores or regions with similar performance.

A cluster ID such as `0`, `1`, or `2` is only an algorithmic label. It is not a ranking or an indication of business value. The analyst must inspect the features and interpret the groups.

## 2. Explore the Features Before Clustering

Before fitting a clustering algorithm, inspect:

- Data types.
- Missing values.
- Feature ranges.
- Feature distributions.
- Relationships between features.

The notebook uses descriptive statistics and histograms to understand the six behavioral features.

### Feature Selection for Clustering

Exclude:

- Identifiers such as `customer_id`.
- Target labels that would not exist in the real business problem.
- Duplicate representations of the same information without a clear reason.
- Features that would not be available at the intended decision point.
- Variables that indirectly encode the answer.

The selected features should reflect the behavior you want the clustering algorithm to discover.

## 3. Feature Scaling

Distance-based clustering algorithms can be affected by differences in feature scale.

For example, `annual_spend` may be measured in thousands, while `discount_rate` is between 0 and 0.4. Without scaling, annual spending may dominate distance calculations.

### StandardScaler

The notebook uses `StandardScaler`:

\[
z = \frac{x - \mu}{\sigma}
\]

Standardization transforms features to have a mean near zero and standard deviation near one in the fitted data.

The notebook compares the distance between two customers before and after scaling:

| Distance | Saved notebook result |
|---|---:|
| Before scaling | 599.90 |
| After scaling | 3.27 |

The purpose of this comparison is to demonstrate how scale can affect distance—not to claim that one distance is universally better.

**Important:** For a predictive workflow, fit preprocessing only on training data to avoid leakage. For this exploratory clustering notebook, the scaler is fitted to the full dataset being analyzed.

## 4. K-Means Clustering

K-Means partitions observations into a selected number of clusters represented by centroids.

### How K-Means Works

1. Initialize the cluster centroids.
2. Assign each observation to its nearest centroid.
3. Recalculate each centroid using the mean of its assigned observations.
4. Repeat until the assignments or centroids stop changing significantly, or the iteration limit is reached.

### Important Parameters

| Parameter | Purpose |
|---|---|
| `n_clusters` | Number of clusters to create |
| `random_state` | Reproducibility |
| `n_init` | Number of initial centroid configurations |
| `max_iter` | Maximum iterations for one run |

The notebook fits a three-cluster K-Means model using:

```python
KMeans(
    n_clusters=3,
    random_state=42,
    n_init=10
)
```

### Saved Result

| Cluster | Customer count |
|---|---:|
| 0 | 178 |
| 1 | 198 |
| 2 | 224 |
| **Total** | **600** |

The saved inertia is **1134.98**.

### Inertia

Inertia is the sum of squared distances between observations and their assigned cluster centers. Lower inertia means points are closer to their assigned centroids.

Inertia generally decreases as the number of clusters increases, so it should not be used alone to decide the best value of `k`.

## 5. Choosing the Number of Clusters

The notebook explores values of `k` from 2 through 8.

### Elbow Method

The Elbow Method plots inertia against the number of clusters. Look for a point where adding more clusters provides smaller improvements in inertia.

The elbow is a guide rather than a strict mathematical rule.

### Silhouette Score

The silhouette score evaluates how close each observation is to its own cluster compared with other clusters.

| Score | General interpretation |
|---|---|
| Close to 1 | Observation is well separated from other clusters |
| Around 0 | Observation may be near a cluster boundary or clusters may overlap |
| Below 0 | Observation may be closer to another cluster |

A higher average silhouette score can indicate better-separated clusters. However, cluster sizes, profiles, stability, and business usefulness should also be considered.

### Decision Checklist for K

Do not select `k` only because it produces the highest silhouette score. Review:

1. The shape of the inertia curve.
2. Silhouette score.
3. Cluster sizes.
4. Differences between cluster profiles.
5. The business action each segment could support.

## 6. Cluster Profiling

A cluster number alone has little business meaning. Cluster profiling summarizes the original, unscaled feature values for each group.

The notebook calculates average feature values and customer counts for each K-Means cluster.

### Questions to Ask

- Which features are notably higher or lower than the overall average?
- How large is each segment?
- Are the groups stable across repeated runs or samples?
- Can the business take a distinct, responsible action for each segment?

### Example Business Interpretation

These are hypotheses that must be supported by the actual cluster profiles:

- High annual spend and frequent orders may indicate highly engaged customers.
- A long time since the last order may suggest a re-engagement opportunity.
- Lower spend with high discount use may indicate price-sensitive behavior.

Validate segment descriptions with domain experts and business outcomes before operational use.

## 7. Visualize Clusters with PCA

The dataset contains six features and cannot be directly visualized in two dimensions without losing information.

**Principal Component Analysis (PCA)** creates new axes called principal components that capture directions of high variance.

In this notebook:

- PCA is used to create a two-dimensional cluster visualization.
- The clustering model is fitted using the full scaled feature set.
- PCA is not used to fit the K-Means model.

### Saved PCA Result

| Component | Explained variance |
|---|---:|
| PC1 | 72.6% |
| PC2 | 9.2% |
| **Total** | **81.8%** |

The 2D visualization is an approximation. It may hide separation that exists in the full feature space. Overlap in the plot does not automatically mean that clustering failed.

## 8. Hierarchical Clustering

Hierarchical clustering builds a hierarchy of clusters. In agglomerative clustering, every observation begins as its own cluster, and clusters are repeatedly merged according to a linkage rule.

### Linkage Methods

| Linkage | Description |
|---|---|
| `ward` | Merges clusters to minimize the increase in within-cluster variance |
| `complete` | Uses the maximum pairwise distance between points in two clusters |
| `average` | Uses the average pairwise distance between clusters |

The notebook fits:

```python
AgglomerativeClustering(
    n_clusters=3,
    linkage="ward"
)
```

### Saved Result

| Cluster | Customer count |
|---|---:|
| 0 | 223 |
| 1 | 202 |
| 2 | 175 |
| **Total** | **600** |

**Saved Silhouette Score:** 0.349

Cluster IDs from K-Means and hierarchical clustering are arbitrary. Do not compare cluster `0` from one algorithm directly with cluster `0` from another. Compare sizes, feature profiles, and evaluation metrics.

## 9. DBSCAN — Density-Based Clustering

DBSCAN groups observations in dense regions and labels observations in sparse regions as noise.

### Parameters

| Parameter | Purpose |
|---|---|
| `eps` | Neighborhood radius |
| `min_samples` | Minimum number of points required to form a dense region |

DBSCAN can discover cluster shapes that K-Means may not represent well and can identify noise points.

However, it can be sensitive to parameter choices and feature scaling. A single `eps` value may not work well when clusters have different densities.

In scikit-learn, noise observations receive label `-1`.

### Initial Notebook Configuration

```python
DBSCAN(
    eps=1.25,
    min_samples=8
)
```

### Saved Result

- Clusters found excluding noise: **1**
- Noise observations: **7**

This result is a starting point for investigation—not a final segmentation. The notebook experiments with multiple `eps` values and compares the number of clusters and noise points.

## 10. Clustering Evaluation Metrics

When ground-truth cluster labels are unavailable, internal metrics can help assess geometric separation and compactness.

| Metric | General direction | What it measures |
|---|---|---|
| Silhouette Score | Higher is generally better | Separation and cohesion |
| Davies–Bouldin Index | Lower is generally better | Similarity between clusters based on dispersion and separation |
| Calinski–Harabasz Index | Higher is generally better | Between-cluster dispersion relative to within-cluster dispersion |

These metrics describe mathematical properties. They do not prove that segments are commercially useful, stable, fair, or actionable.

For DBSCAN, the notebook excludes noise points from metric calculations when applicable. Metrics are calculated only when the evaluated data contains a valid number of clusters.

## Practical Exercises

### Exercise 1 — Customer-Level Data

1. Confirm that each `customer_id` is unique.
2. Display the five customers with the highest annual spend.
3. Explain why `customer_id` is not a behavioral feature.

### Exercise 2 — Feature Selection

Choose at least four behavioral features. Explain what customer behavior each feature represents.

### Exercise 3 — Scaling

1. Fit a `StandardScaler` to the selected features.
2. Confirm that transformed means are near zero.
3. Explain why scaling is usually important for K-Means and KNN, but is not generally required in the same way for decision trees.

### Exercise 4 — Four Clusters

Fit K-Means with `n_clusters=4`. Store the labels in `kmeans_cluster_4`.

Compare the cluster sizes with the three-cluster solution. Explain why more clusters do not automatically produce a better business solution.

### Exercise 5 — Select K

Review the Elbow and Silhouette plots. Recommend a value of `k` for AdventureWorks.

Support your recommendation with:
- At least two observations from the plots or metrics.
- One business consideration.

### Exercise 6 — Business Cluster Profiles

For every cluster, write:

- A descriptive segment name.
- Two supporting metrics.
- One possible action for marketing or customer experience.
- One limitation or risk.

Do not name a segment based only on its cluster ID.

### Exercise 7 — Hierarchical Linkage

Change the linkage method from `ward` to `complete`.

Compare:
- Silhouette score.
- Cluster sizes.
- Profile differences.

### Exercise 8 — DBSCAN Parameters

Choose two `eps` values from the experiment. Explain the trade-off between creating more clusters and labeling observations as noise.

If DBSCAN finds one cluster or labels most customers as noise, describe what you would investigate next.

## Mini Project — AdventureWorks Customer Segmentation

### Business Request

The AdventureWorks Customer Experience team wants an evidence-based customer segmentation and practical recommendations for each segment.

### Tasks

1. Confirm that one row represents one customer.
2. Select at least four behavioral features and exclude identifiers.
3. Explore distributions, ranges, and missing values.
4. Scale the selected features and explain why.
5. Fit K-Means with at least two values of `k`.
6. Select a solution using the Elbow Method, Silhouette Score, cluster sizes, and business interpretability.
7. Profile the clusters using original feature values.
8. Visualize the clusters using PCA and explain its limitations.
9. Compare K-Means with either Agglomerative Clustering or DBSCAN.
10. Communicate segment names, evidence, recommendations, and limitations.

### Deliverables

- Completed notebook with reproducible code.
- Cluster profile table.
- At least one visualization.
- One-page business summary.

### Suggested Report Structure

| Section | Content |
|---|---|
| Objective | Business question and unit of analysis |
| Data | Features selected and preparation |
| Method | Algorithm, parameters, and rationale |
| Results | Cluster sizes, profiles, and metrics |
| Recommendations | Actions supported by evidence |
| Limitations | Data, algorithm, and interpretation risks |

## Knowledge Check

1. What is the main difference between supervised and unsupervised learning?
2. Why should customer IDs normally be excluded from clustering?
3. Why is feature scaling important for K-Means?
4. What does a centroid represent?
5. Why does inertia tend to decrease as the number of clusters increases?
6. What does a silhouette score near zero suggest?
7. What is one advantage of hierarchical clustering?
8. What does DBSCAN label `-1` represent?
9. Why should cluster IDs not be interpreted as rankings?
10. Why are cluster profiles important for business use?

## Readiness Checklist

- [ ] Explain unsupervised learning and clustering.
- [ ] Identify the correct unit of analysis.
- [ ] Select meaningful features and remove identifiers.
- [ ] Explain why scaling matters for distance-based algorithms.
- [ ] Fit and interpret K-Means.
- [ ] Use inertia and silhouette score as diagnostic tools.
- [ ] Profile clusters using original feature units.
- [ ] Explain PCA's role in visualization and its limitations.
- [ ] Describe K-Means, Agglomerative Clustering, and DBSCAN.
- [ ] Communicate business recommendations with evidence and limitations.

## Key Takeaways

1. Unsupervised learning discovers structure when no target label is available.
2. The unit of analysis must match the business question.
3. Feature selection and scaling can strongly affect clustering.
4. K-Means requires a chosen number of clusters.
5. Inertia and silhouette score are diagnostic tools—not automatic decision rules.
6. Cluster IDs are arbitrary and require profiling.
7. PCA provides a simplified visual representation of high-dimensional data.
8. Hierarchical clustering and DBSCAN offer different clustering approaches.
9. Internal metrics do not guarantee business value.
10. A professional clustering workflow includes validation, interpretation, and responsible recommendations.

---

**End of Notebook 16 — Unsupervised Learning & Clustering**
