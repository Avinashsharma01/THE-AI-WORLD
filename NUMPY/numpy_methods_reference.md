# NumPy Most Used Methods - Quick Reference

A concise reference of the most commonly used NumPy methods with short definitions.

## Array Creation

| Method                          | Definition                                 |
| ------------------------------- | ------------------------------------------ |
| `np.array(data)`                | Create array from list/tuple/array-like    |
| `np.zeros(shape)`               | Create array filled with zeros             |
| `np.ones(shape)`                | Create array filled with ones              |
| `np.empty(shape)`               | Create uninitialized array                 |
| `np.full(shape, value)`         | Create array filled with specified value   |
| `np.arange(start, stop, step)`  | Create array with evenly spaced values     |
| `np.linspace(start, stop, num)` | Create array with linearly spaced values   |
| `np.eye(n)`                     | Create identity matrix                     |
| `np.diag(v)`                    | Create diagonal matrix or extract diagonal |

## Array Properties

| Method         | Definition                    |
| -------------- | ----------------------------- |
| `arr.shape`    | Dimensions of array           |
| `arr.size`     | Total number of elements      |
| `arr.ndim`     | Number of dimensions          |
| `arr.dtype`    | Data type of elements         |
| `arr.itemsize` | Size of each element in bytes |
| `arr.nbytes`   | Total bytes consumed          |

## Array Manipulation

| Method                       | Definition                                |
| ---------------------------- | ----------------------------------------- |
| `arr.reshape(shape)`         | Change array shape without changing data  |
| `arr.ravel()`                | Return flattened array (view if possible) |
| `arr.flatten()`              | Return flattened array (always copy)      |
| `arr.transpose()` or `arr.T` | Transpose array                           |
| `np.concatenate([a1, a2])`   | Join arrays along existing axis           |
| `np.hstack([a1, a2])`        | Stack arrays horizontally (column-wise)   |
| `np.vstack([a1, a2])`        | Stack arrays vertically (row-wise)        |
| `np.split(arr, sections)`    | Split array into multiple sub-arrays      |

## Indexing and Selection

| Method                      | Definition                                     |
| --------------------------- | ---------------------------------------------- |
| `arr[index]`                | Basic indexing and slicing                     |
| `arr[arr > 0]`              | Boolean indexing                               |
| `np.where(condition, x, y)` | Return elements from x or y based on condition |
| `np.argmax(arr)`            | Indices of maximum values                      |
| `np.argmin(arr)`            | Indices of minimum values                      |
| `np.nonzero(arr)`           | Indices of non-zero elements                   |

## Mathematical Operations

| Method                         | Definition                  |
| ------------------------------ | --------------------------- |
| `np.add(a, b)` or `a + b`      | Element-wise addition       |
| `np.subtract(a, b)` or `a - b` | Element-wise subtraction    |
| `np.multiply(a, b)` or `a * b` | Element-wise multiplication |
| `np.divide(a, b)` or `a / b`   | Element-wise division       |
| `np.power(a, b)` or `a ** b`   | Element-wise exponentiation |
| `np.sqrt(arr)`                 | Square root                 |
| `np.exp(arr)`                  | Exponential (e^x)           |
| `np.log(arr)`                  | Natural logarithm           |
| `np.abs(arr)`                  | Absolute value              |

## Trigonometric Functions

| Method           | Definition      |
| ---------------- | --------------- |
| `np.sin(arr)`    | Sine            |
| `np.cos(arr)`    | Cosine          |
| `np.tan(arr)`    | Tangent         |
| `np.arcsin(arr)` | Inverse sine    |
| `np.arccos(arr)` | Inverse cosine  |
| `np.arctan(arr)` | Inverse tangent |

## Statistical Functions

| Method                      | Definition            |
| --------------------------- | --------------------- |
| `np.sum(arr, axis=None)`    | Sum of array elements |
| `np.mean(arr, axis=None)`   | Arithmetic mean       |
| `np.median(arr, axis=None)` | Median value          |
| `np.std(arr, axis=None)`    | Standard deviation    |
| `np.var(arr, axis=None)`    | Variance              |
| `np.min(arr, axis=None)`    | Minimum value         |
| `np.max(arr, axis=None)`    | Maximum value         |
| `np.percentile(arr, q)`     | q-th percentile       |

## Sorting and Searching

| Method                         | Definition                                    |
| ------------------------------ | --------------------------------------------- |
| `np.sort(arr)`                 | Return sorted copy of array                   |
| `arr.sort()`                   | Sort array in-place                           |
| `np.argsort(arr)`              | Indices that would sort array                 |
| `np.searchsorted(arr, values)` | Find indices to insert values in sorted array |
| `np.unique(arr)`               | Find unique elements                          |

## Linear Algebra

| Method                       | Definition                   |
| ---------------------------- | ---------------------------- |
| `np.dot(a, b)`               | Dot product                  |
| `np.matmul(a, b)` or `a @ b` | Matrix multiplication        |
| `np.linalg.inv(arr)`         | Matrix inverse               |
| `np.linalg.det(arr)`         | Matrix determinant           |
| `np.linalg.eig(arr)`         | Eigenvalues and eigenvectors |
| `np.linalg.solve(a, b)`      | Solve linear system ax = b   |
| `np.linalg.norm(arr)`        | Matrix or vector norm        |

## Random Numbers

| Method                               | Definition                         |
| ------------------------------------ | ---------------------------------- |
| `np.random.rand(shape)`              | Random values from uniform [0,1)   |
| `np.random.randn(shape)`             | Random values from standard normal |
| `np.random.randint(low, high, size)` | Random integers                    |
| `np.random.choice(arr, size)`        | Random sample from array           |
| `np.random.shuffle(arr)`             | Shuffle array in-place             |
| `np.random.seed(n)`                  | Set random seed                    |

## Array Testing

| Method                 | Definition                                             |
| ---------------------- | ------------------------------------------------------ |
| `np.isnan(arr)`        | Test for NaN values                                    |
| `np.isinf(arr)`        | Test for infinity                                      |
| `np.isfinite(arr)`     | Test for finite values                                 |
| `np.allclose(a, b)`    | Test if arrays are element-wise equal within tolerance |
| `np.array_equal(a, b)` | Test if arrays are exactly equal                       |

## Type Conversion

| Method              | Definition                        |
| ------------------- | --------------------------------- |
| `arr.astype(dtype)` | Cast array to specified data type |
| `np.int32(arr)`     | Convert to 32-bit integer         |
| `np.float64(arr)`   | Convert to 64-bit float           |
| `np.bool_(arr)`     | Convert to boolean                |

## File I/O

| Method                     | Definition                                     |
| -------------------------- | ---------------------------------------------- |
| `np.save(file, arr)`       | Save array to binary file (.npy)               |
| `np.load(file)`            | Load array from binary file                    |
| `np.savez(file, **arrays)` | Save multiple arrays to compressed file (.npz) |
| `np.savetxt(file, arr)`    | Save array to text file                        |
| `np.loadtxt(file)`         | Load array from text file                      |

## Broadcasting and Reshaping

| Method                        | Definition                        |
| ----------------------------- | --------------------------------- |
| `np.broadcast_to(arr, shape)` | Broadcast array to new shape      |
| `np.expand_dims(arr, axis)`   | Expand array dimensions           |
| `np.squeeze(arr)`             | Remove single-dimensional entries |
| `np.tile(arr, reps)`          | Repeat array                      |
| `np.repeat(arr, repeats)`     | Repeat elements of array          |

## Logical Operations

| Method                 | Definition                    |
| ---------------------- | ----------------------------- |
| `np.logical_and(a, b)` | Element-wise logical AND      |
| `np.logical_or(a, b)`  | Element-wise logical OR       |
| `np.logical_not(arr)`  | Element-wise logical NOT      |
| `np.logical_xor(a, b)` | Element-wise logical XOR      |
| `np.all(arr)`          | Test if all elements are True |
| `np.any(arr)`          | Test if any element is True   |

## Memory and Performance

| Method                      | Definition                      |
| --------------------------- | ------------------------------- |
| `arr.copy()`                | Create a copy of array          |
| `arr.view()`                | Create a view of array          |
| `np.may_share_memory(a, b)` | Check if arrays share memory    |
| `arr.flags`                 | Information about memory layout |

---

## Usage Examples

```python
import numpy as np

# Create arrays
arr = np.array([1, 2, 3, 4, 5])
zeros = np.zeros((3, 3))
ones = np.ones(5)

# Basic operations
result = arr * 2
mean_val = np.mean(arr)
sorted_arr = np.sort(arr)

# Reshape and manipulate
matrix = arr.reshape(1, 5)
flattened = matrix.flatten()

# Mathematical operations
sqrt_vals = np.sqrt(arr)
sin_vals = np.sin(arr)

# Boolean indexing
filtered = arr[arr > 3]

# Linear algebra
A = np.random.rand(3, 3)
b = np.random.rand(3)
x = np.linalg.solve(A, b)
```

---

_This reference covers the most frequently used NumPy methods. For complete documentation, visit [numpy.org](https://numpy.org/doc/stable/)._
