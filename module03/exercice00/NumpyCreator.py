from collections.abc import Iterable
import numpy as np
from numpy.random import default_rng

class NumpyCreator:
    def __init__(self, seed=None):
        self.rng = default_rng(seed)

    def from_list(self, lst, dtype=None):
        if not isinstance(lst, list):
            return None
        try:
            return np.array(lst, dtype=dtype)
        except (ValueError, TypeError):
            return None

    def from_tuple(self, tpl, dtype=None):
        if not isinstance(tpl, tuple):
            return None
        try:
            return np.array(tpl, dtype=dtype)
        except (ValueError, TypeError):
            return None

    def from_iterable(self, itr, dtype=None):
        if not isinstance(itr, Iterable):
            return None
        try:
            return np.array(list(itr), dtype=dtype)
        except (ValueError, TypeError):
            return None

    def from_shape(self, shape, value=0):
        if not isinstance(shape, tuple):
            return None
        try:
            return np.full(shape, value)
        except (ValueError, TypeError):
            return None


    def random(self, shape, dtype=None):
        if not isinstance(shape, tuple):
            return None
        try:
            arr = self.rng.random(shape)
            return arr.astype(dtype=dtype) if dtype is not None else arr
        except (ValueError, TypeError):
            return None
        

    def identity(self, n, dtype=None):
        if not isinstance(n, int) or isinstance(n, bool) or n < 0:
            return None
        try:
            return np.eye(n, dtype=dtype)
        except (ValueError, TypeError):
            return None