# Common constants or utility functions can be placed here.
import numpy as np

def clip_value(value, min_val, max_val):
    return max(min(value, max_val), min_val)
