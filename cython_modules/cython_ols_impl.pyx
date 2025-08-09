# Compiler directives for optimization
# distutils: language = c
# cython: boundscheck=False, wraparound=False, cdivision=True, initializedcheck=False

import numpy as np
cimport numpy as np
cimport cython

# Initialize the NumPy C-API
np.import_array()

# Use 'cpdef' to create a function accessible from both Python and C
cpdef cython_ols(np.ndarray[np.float64_t, ndim=2] X, np.ndarray[np.float64_t, ndim=1] y):
    """
    Calculates OLS coefficients using numpy.linalg.lstsq for better compatibility.

    Args:
        X (np.ndarray): Design matrix of shape (n_samples, n_features).
                        Should be C-contiguous.
        y (np.ndarray): Dependent variable vector of shape (n_samples,).

    Returns:
        np.ndarray: The calculated OLS coefficients (beta).
    """
    # --- Input Validation ---
    if X.shape[0] != y.shape[0]:
        raise ValueError("X and y must have the same number of samples.")
    if X.shape[0] < X.shape[1]:
        raise ValueError("Cannot have more features than samples.")

    # Use numpy's least squares solver for better compatibility
    # This is still quite fast and doesn't require direct LAPACK calls
    coeffs, residuals, rank, s = np.linalg.lstsq(X, y, rcond=None)
    
    return coeffs