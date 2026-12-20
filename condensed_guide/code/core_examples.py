"""Three independent examples printed in the condensed study guide."""
from itertools import combinations
import json
import numpy as np
from sklearn.datasets import load_wine
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split, StratifiedKFold, GridSearchCV
from sklearn.metrics import f1_score
from sklearn.cluster import DBSCAN

# EXAMPLE:PIPELINE
X, y = load_wine(return_X_y=True, as_frame=True)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, stratify=y, random_state=42
)
pipe = make_pipeline(
    SimpleImputer(strategy="median"),
    StandardScaler(),
    LogisticRegression(max_iter=3000, random_state=42),
)
cv = StratifiedKFold(n_splits=4, shuffle=True, random_state=42)
search = GridSearchCV(
    pipe, {"logisticregression__C": [0.1, 1., 10.]},
    scoring="f1_macro", cv=cv, refit=True,
)
search.fit(X_train, y_train)
pred = search.predict(X_test)
assert len(pred) == len(y_test)
test_f1 = f1_score(y_test, pred, average="macro")
# END:PIPELINE

# EXAMPLE:SUPPORT
baskets = list(map(set, ["ABC", "AB", "AC", "BC", "ABC"]))
items = sorted(set().union(*baskets))
counts = {}
for size in range(1, len(items) + 1):
    for candidate in combinations(items, size):
        counts[candidate] = sum(set(candidate) <= t for t in baskets)
n = len(baskets)
s_a = counts[("A",)] / n
s_b = counts[("B",)] / n
s_ab = counts[("A", "B")] / n
confidence = s_ab / s_a
lift = confidence / s_b
assert np.isclose(lift, 0.9375)
# END:SUPPORT

# EXAMPLE:DBSCAN
points = np.array([0., .1, .2, .3, 1., 2., 2.1, 2.2])[:, None]
db = DBSCAN(eps=.11, min_samples=3).fit(points)
assert db.core_sample_indices_.tolist() == [1, 2, 6]
assert db.labels_.tolist() == [0, 0, 0, 0, -1, 1, 1, 1]
# END:DBSCAN

if __name__ == "__main__":
    print(json.dumps({
        "train_shape": list(X_train.shape),
        "test_shape": list(X_test.shape),
        "best_parameters": search.best_params_,
        "cv_macro_f1": search.best_score_,
        "test_macro_f1": test_f1,
        "basket_lift": lift,
        "dbscan_labels": db.labels_.tolist(),
    }, indent=2))
