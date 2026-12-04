# 레슨 05/02 테스트: k-means 수렴과 군집 복원, 팔꿈치 곡선, PCA 설명 분산
import importlib.util
import pathlib

import numpy as np

_p = pathlib.Path(__file__).resolve().parents[1] / "main.py"
_spec = importlib.util.spec_from_file_location("lesson_groups", _p)
m = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(m)

X, TRUE = m.make_groups()
HIST = m.kmeans(X, 3, seed=0)


def test_the_total_distance_never_goes_up_between_rounds():
    inert = [h[2] for h in HIST]
    assert all(b <= a + 1e-9 for a, b in zip(inert, inert[1:]))


def test_every_point_belongs_to_its_nearest_centre():
    c, lab, _ = HIST[-1]
    near = np.argmin(((X[:, None] - c[None]) ** 2).sum(-1), axis=1)
    assert np.array_equal(lab, near)


def test_three_clouds_are_recovered_without_being_told_the_labels():
    _, lab, _ = HIST[-1]
    assert m.purity(lab, TRUE) >= 0.95 and len(set(lab)) == 3


def test_one_group_leaves_the_full_spread_as_the_distance():
    one = m.kmeans(X, 1, seed=0)[-1]
    assert np.isclose(one[2], ((X - X.mean(0)) ** 2).sum())


def test_more_groups_never_raise_the_distance_and_the_elbow_sits_at_three():
    e = m.elbow(X, range(1, 7))
    assert all(b <= a + 1e-9 for a, b in zip(e, e[1:]))
    assert e[1] - e[2] > 10 * (e[2] - e[3])  # the last big drop is 2 -> 3 groups


def test_explained_variance_shares_are_sorted_and_add_to_one():
    Z = m.make_plane()
    _, ratio = m.pca(Z, 3)
    assert np.isclose(ratio.sum(), 1) and np.all(np.diff(ratio) <= 1e-12)


def test_two_directions_carry_almost_all_of_a_flat_cloud():
    Z = m.make_plane()
    comps, ratio = m.pca(Z, 2)
    assert ratio.sum() >= 0.95
    back = (Z - Z.mean(0)) @ comps.T @ comps + Z.mean(0)
    assert np.mean((Z - back) ** 2) < 0.02
