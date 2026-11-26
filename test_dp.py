import numpy as np
from dp import best_response, nash_pairs, monopoly_pair

TABLE = np.array([[0.5, 1, 1],
                  [0,   1, 2],
                  [0,   0, 1.5]])

def test_best_response():
    assert best_response(TABLE, 2) == [1]
    assert best_response(TABLE, 1) == [0, 1]

def test_nash_pairs():
    assert nash_pairs(TABLE) == [(0,0), (1,1)]

def test_monopoly_pair():
    assert monopoly_pair(TABLE) == (2,2)