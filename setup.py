# File: setup.py

from setuptools import setup, Extension
from Cython.Build import cythonize
import numpy as np

# Define the C extension module
extensions = [
    Extension(
        name="cython_modules.cython_ols_impl",           # Use dot notation for package structure
        sources=["cython_modules/cython_ols_impl.pyx"], # The Cython source file
        include_dirs=[np.get_include()], # Crucial for finding NumPy C headers
    )
]

# Run the setup
setup(
    ext_modules=cythonize(
        extensions,
        compiler_directives={'language_level': "3"} # Use Python 3 syntax
    )
)