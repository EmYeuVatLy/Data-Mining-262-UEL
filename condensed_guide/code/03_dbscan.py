import numpy as np
from sklearn.cluster import DBSCAN

points = np.array([0., .1, .2, .3, 1., 2., 2.1, 2.2])[:, None]
db = DBSCAN(eps=.11, min_samples=3).fit(points)
assert db.core_sample_indices_.tolist() == [1, 2, 6]
assert db.labels_.tolist() == [0, 0, 0, 0, -1, 1, 1, 1]
