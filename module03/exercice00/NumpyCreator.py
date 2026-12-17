import numpy as np

class NumpyCreator:
    def from_list(self, lst):
        if not isinstance(lst, list):
            return None
        try:
            return np.array(lst)
        except ValueError:
            return None

    def from_tuple(self, tpl):
        if not isinstance(tpl, tuple):
            return None
        try:
            return np.array(tpl)
        except ValueError:
            return None

    def from_iterable(self, itr):
        return np.array(itr)

    def from_shape(self, shape, value=0):
        return np.array()

    def random(self, shape):
        pass

    def identity(self, n):
        pass