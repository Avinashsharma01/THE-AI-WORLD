# NumPy: From Zero to Advanced (Practical Guide)

A practical, end-to-end guide to mastering NumPy arrays for fast numerical computing in Python.

-   Audience: Beginners → Advanced practitioners
-   Prereqs: Basic Python; pandas helpful but not required

## Table of Contents

1. Setup and Installation
2. ndarray Basics (shape, dtype, strides)
3. Array Creation Routines
4. Dtypes and Casting
5. Indexing, Slicing, Fancy Indexing, Boolean Masks
6. Broadcasting (Core Rules and Patterns)
7. Vectorized Ops and ufuncs
8. Reductions, Accumulations, Axis Semantics
9. Reshaping, Transpose, Ravel/Flatten
10. Stacking and Splitting
11. Sorting, argsort, lexsort, partition
12. Random (Generator API)
13. Linear Algebra (np.linalg, einsum)
14. FFT (np.fft)
15. Statistics
16. NaN, Inf, Masked Arrays
17. Performance Tips (views vs copies, memory order, numba)
18. Structured Arrays and Records
19. Datetimes and Timedeltas
20. File I/O (npy, npz, text, memmap)
21. Interop with pandas
22. Common Pitfalls & Gotchas
23. Mini Projects & Exercises
24. Quick Reference Cheat Sheet

---

## 1) Setup and Installation

Windows PowerShell:

```powershell
py -m pip install --upgrade pip
py -m pip install numpy
```

Import and version:

```python
import numpy as np
np.__version__
```

---

## 2) ndarray Basics (shape, dtype, strides)

```python
import numpy as np

arr = np.array([[1, 2, 3], [4, 5, 6]], dtype=np.int32)
arr.shape      # (2, 3)
arr.ndim       # 2
arr.dtype      # int32
arr.strides    # step sizes in bytes
arr.size       # 6
arr.itemsize   # 4 bytes
arr.nbytes     # 24 bytes total
```

ndarray is a homogeneous, fixed-size contiguous block of memory with fast vectorized ops.

---

## 3) Array Creation Routines

```python
np.zeros((2,3))
np.ones((2,3), dtype=np.float64)
np.empty((3,3))                # uninitialized
np.full((2,2), fill_value=7)
np.arange(0, 10, 2)            # step
np.linspace(0, 1, 5)           # inclusive endpoints
np.eye(3)                      # identity
np.diag([1,2,3])               # diagonal from 1D
np.random.default_rng(42).normal(size=(2,3))
```

---

## 4) Dtypes and Casting

```python
x = np.array([1, 2, 3], dtype=np.int16)
y = x.astype(np.float32)
y.dtype

# Safe casting
np.can_cast(np.float32, np.float64)  # True
np.can_cast(np.float64, np.int32, casting='safe')  # False
```

Common dtypes: int8/16/32/64, float32/64, bool, complex64/128, datetime64, timedelta64, object.

---

## 5) Indexing, Slicing, Fancy Indexing, Boolean Masks

```python
A = np.arange(12).reshape(3,4)
A[0, 1]           # scalar
A[0]              # 1st row
A[:, 1:3]         # slice columns 1..2

# Fancy indexing (array of indices)
rows = np.array([0, 2])
cols = np.array([1, 3])
A[rows, cols]     # picks (0,1) and (2,3)

# Boolean mask
mask = A % 2 == 0
A[mask]

# Assign via mask
B = A.copy()
B[B % 2 == 1] = -1
```

Slices are views (no copy) when possible; fancy indexing returns copies.

---

## 6) Broadcasting (Core Rules and Patterns)

Align trailing dimensions; size-1 dims are stretched to match.

```python
x = np.arange(3)           # shape (3,)
y = np.arange(6).reshape(2,3)  # shape (2,3)
x + y  # result shape (2,3)

# Add column vector to matrix
col = np.array([[10],[20]])   # shape (2,1)
y + col
```

Broadcasting fails when non-singleton dims differ.

---

## 7) Vectorized Ops and ufuncs

```python
x = np.linspace(-np.pi, np.pi, 5)
np.sin(x), np.cos(x)
np.add(x, 2), np.multiply(x, x)

# out param to reuse buffers
out = np.empty_like(x)
np.square(x, out=out)

# ufunc with reduce/accumulate
np.add.reduce([1,2,3,4])       # 10
np.multiply.accumulate([1,2,3,4])  # [1,2,6,24]
```

---

## 8) Reductions, Accumulations, Axis Semantics

```python
M = np.arange(12).reshape(3,4)
M.sum()           # all elements
M.sum(axis=0)     # column-wise
M.sum(axis=1)     # row-wise
M.mean(axis=None) # same as overall
M.max(axis=1)
M.argmin(axis=0)
```

`keepdims=True` preserves reduced axes.

---

## 9) Reshaping, Transpose, Ravel/Flatten

```python
x = np.arange(8)
x.reshape(2,4)
x.reshape(2, -1)     # infer second dim
x.reshape(-1, 2, 2)   # infer first dim

M = np.arange(6).reshape(2,3)
M.T                    # transpose
M.ravel(order='C')     # view if possible
M.flatten(order='F')   # always copy
```

---

## 10) Stacking and Splitting

```python
a = np.array([[1,2],[3,4]])
b = np.array([[5,6],[7,8]])
np.hstack([a,b])  # columns
np.vstack([a,b])  # rows
np.dstack([a,b])  # depth (3rd axis)

# Split
u = np.arange(8)
np.split(u, 4)           # 4 equal parts
np.array_split(u, 3)     # near-equal parts
```

---

## 11) Sorting, argsort, lexsort, partition

```python
x = np.array([3,1,2,5,4])
np.sort(x)
x.argsort()

# Partial sort (kth element to position)
np.partition(x, 2)

# Lexsort: sort by secondary then primary key
keys_secondary = np.array([1,1,2,2,1])
keys_primary = np.array([5,2,3,1,4])
idx = np.lexsort((keys_primary, keys_secondary))
(keys_secondary[idx], keys_primary[idx])
```

---

## 12) Random (Generator API)

```python
rng = np.random.default_rng(123)
rng.integers(0, 10, size=5)
rng.normal(loc=0, scale=1, size=(2,3))
rng.choice(["A","B","C"], size=5, replace=True, p=[0.2,0.5,0.3])
```

Prefer `Generator` over legacy `np.random.*` for reproducibility.

---

## 13) Linear Algebra (np.linalg, einsum)

```python
A = np.array([[3.,1.],[1.,2.]])
b = np.array([9.,8.])
np.linalg.solve(A, b)      # solve Ax=b
np.linalg.eig(A)
np.linalg.svd(A)

# Matrix multiply and einsum
X = rng.normal(size=(100, 50))
W = rng.normal(size=(50, 10))
Y = X @ W                   # matmul
Y2 = np.einsum('ik,kj->ij', X, W)  # same via einsum
```

---

## 14) FFT (np.fft)

```python
sig = np.sin(np.linspace(0, 2*np.pi, 128))
F = np.fft.rfft(sig)
mag = np.abs(F)
```

---

## 15) Statistics

```python
x = rng.normal(size=1000)
np.mean(x), np.std(x, ddof=1), np.percentile(x, [5,50,95])
np.corrcoef(rng.normal(size=100), rng.normal(size=100))
```

---

## 16) NaN, Inf, Masked Arrays

```python
x = np.array([1.0, np.nan, np.inf, -np.inf])
np.isfinite(x), np.isnan(x)

# Masked arrays
import numpy.ma as ma
m = ma.array([1,2,ma.masked,4])
m.mean()   # ignores masked
```

---

## 17) Performance Tips

-   Prefer vectorized ufuncs over Python loops.
-   Minimize copies: use views; avoid fancy indexing for large slices when possible.
-   Control memory layout: order='C' (row-major) vs order='F' (column-major).
-   Preallocate output and use `out=` in ufuncs.
-   Use `numba` for tight loops on arrays; or `einsum` for fused operations.
-   Keep dtypes consistent to avoid upcasting.

```python
# Preallocation example
out = np.empty_like(X)
np.square(X, out=out)
```

---

## 18) Structured Arrays and Records

```python
dtype = np.dtype([('name','U10'),('age','i4'),('score','f4')])
rec = np.array([('Ana',28,9.5),('Ben',34,8.1)], dtype=dtype)
rec['name'], rec['age']
```

---

## 19) Datetimes and Timedeltas

```python
dates = np.array(['2024-01-01','2024-01-03'], dtype='datetime64[D]')
deltas = np.diff(dates)  # timedelta64[D]
(dates + 7).astype('datetime64[D]')
```

---

## 20) File I/O (npy, npz, text, memmap)

```python
x = np.arange(5)
np.save('x.npy', x)
np.load('x.npy')

np.savez('data.npz', x=x, y=x**2)
w = np.load('data.npz')
w['y']

# Text
np.savetxt('x.txt', x)
np.loadtxt('x.txt')

# Memory-mapped arrays (work with big arrays on disk)
mm = np.memmap('big.dat', dtype='float32', mode='w+', shape=(1000,1000))
mm[:10,:10] = 1.0
mm.flush()
```

---

## 21) Interop with pandas

```python
import pandas as pd
arr = np.arange(6).reshape(3,2)
df = pd.DataFrame(arr, columns=['A','B'])
arr2 = df.to_numpy()
```

---

## 22) Common Pitfalls & Gotchas

-   Fancy indexing returns copies (modifications won’t reflect in original).
-   Beware integer division and dtype upcasting (e.g., int32 + float64 -> float64).
-   Broadcasting mismatches raise errors; verify shapes.
-   Reshape preserves data order; be explicit with `order` when needed.
-   Python lists are slow; convert early to NumPy arrays.

---

## 23) Mini Projects & Exercises

1. Vectorized distance matrix: Given X (n x d) and Y (m x d), compute pairwise Euclidean distances using broadcasting and/or einsum.
2. Rolling window operations: Implement a 1D moving average using convolution (np.convolve) and compare to naive loops.
3. Linear regression from scratch: Solve (X^T X) w = X^T y using `np.linalg.solve`, compare with gradient descent.
4. Image processing toy: Create a 2D Gaussian kernel and apply with `scipy.signal.convolve2d` (optional SciPy).

---

## 24) Quick Reference Cheat Sheet

-   Create: `np.array`, `np.zeros`, `np.ones`, `np.arange`, `np.linspace`, `np.eye`
-   Index: `A[i,j]`, slices `A[:, 1:3]`, mask `A[A>0]`, fancy `A[[0,2],[1,3]]`
-   Shape: `reshape`, `ravel`, `flatten`, transpose `.T`
-   Combine: `hstack`, `vstack`, `dstack`, `concatenate`, `split`
-   Math: `np.add`, `np.multiply`, `np.sin`, `np.exp`, `@` for matmul
-   Reduce: `sum`, `mean`, `std`, `argmax`, with `axis=`
-   Random: `rng = np.random.default_rng(seed)`; `integers`, `normal`, `choice`
-   Linalg: `solve`, `eig`, `svd`, `einsum`
-   IO: `save`, `load`, `savez`, `savetxt`, `loadtxt`, `memmap`
-   NaN/Inf: `np.isnan`, `np.isfinite`, masked arrays via `numpy.ma`

---

Need a notebook version or sample tasks implemented? Ask and a starter notebook can be generated in this folder.
