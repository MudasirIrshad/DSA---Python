# 📘 Time Complexity --- Complete Beginner Friendly Notes (With Code)

------------------------------------------------------------------------

## 📌 What is Time Complexity?

Time Complexity tells us how execution time of a program grows as input
size (n) increases.

In simple words: If input becomes bigger, how much slower (or faster)
your program becomes.

👉 Important Rule: We only focus on the part of code that takes maximum
time.

👉 Why? Because smaller operations do not affect overall performance
much.

------------------------------------------------------------------------

## 📊 Why Time Complexity Matters?

-   Helps us write efficient programs
-   Helps compare multiple solutions for the same problem
-   Helps avoid slow and unusable software

👉 Real Life Example: If one algorithm takes 1 second and another takes
1 hour for large input, we must choose the faster one.

Less Time Complexity = Better Performance 🚀

------------------------------------------------------------------------

## 📈 Time Complexity Comparison (Fast ➝ Slow)

O(1) \< O(log log n) \< O(log n) \< O(n) \< O(n²) \< O(n³) \< ... \<
O(2ⁿ)

Where: n = input size

👉 Key Idea: As we move right → algorithms become slower.

------------------------------------------------------------------------

## 📐 Mathematical Functions (Understanding Growth)

### 1. Constant Function

y = 5\
y = 10

👉 Output does not depend on input.

Definition: No matter how big input is, time remains same.

Time Complexity: O(1)

------------------------------------------------------------------------

### 2. Linear Function

y = 2x + 5 ≈ x

👉 Growth is directly proportional to input.

Definition: If input doubles, time also doubles.

Time Complexity: O(n)

------------------------------------------------------------------------

### 3. Quadratic Function

y = 2x² + 3x - 5 ≈ x²

👉 Growth increases very fast.

Definition: If input doubles, time becomes 4 times.

Time Complexity: O(n²)

------------------------------------------------------------------------

### 4. Cubic Function

y = x³

👉 Even faster growth than quadratic.

Definition: If input doubles, time becomes 8 times.

Time Complexity: O(n³)

------------------------------------------------------------------------

### 5. Logarithmic Function

y = log(x)

👉 Very slow growth (good for performance).

Definition: We reduce problem size step by step (usually divide by 2).

Time Complexity: O(log n)

------------------------------------------------------------------------

### 6. Exponential Function

y = 3ˣ + 3 ≈ 3ˣ

👉 Extremely fast growth (very slow in execution).

Definition: Time increases exponentially with input.

Time Complexity: O(2ⁿ), O(3ⁿ)

------------------------------------------------------------------------

## 🔍 Types of Time Complexity Analysis

### 1. Best Case (Omega Notation)

Ω(n)

Definition: Minimum time taken when everything is ideal.

Example: Searching element found at first position.

------------------------------------------------------------------------

### 2. Average Case (Theta Notation)

Θ(n log n)

Definition: Expected time taken in normal scenarios.

------------------------------------------------------------------------

### 3. Worst Case (Big-O Notation)

O(n²)

Definition: Maximum time taken when situation is worst.

👉 Important: We always focus on Worst Case.

------------------------------------------------------------------------

## ⚡ Types of Time Complexity With Code Examples

------------------------------------------------------------------------

### 1. Constant Time Complexity --- O(1)

Definition: Execution time does NOT depend on input size.

Example:

``` python
x = 5
print(x)
```

Explanation: Only 2 operations → always constant.

------------------------------------------------------------------------

``` python
x = 5

if x == 5:
    print("hello")
else:
    print("welcome")
```

Explanation: Condition check is constant → O(1)

------------------------------------------------------------------------

``` python
for i in range(100):
    print(i)
```

Explanation: Fixed loop → does not depend on n

O(100) → O(1)

------------------------------------------------------------------------

### 2. Linear Time Complexity --- O(n)

Definition: Execution time increases linearly with input.

Example:

``` python
n = 10

for i in range(n):
    print(i)
```

Explanation: Loop runs n times.

If n increases → time increases.

------------------------------------------------------------------------

### 3. Quadratic Time Complexity --- O(n²)

Definition: Nested loops cause squared growth.

Example:

``` python
n = 5
m = 10

for i in range(n):
    for j in range(m):
        print("hello")
```

Explanation: Outer loop runs n times\
Inner loop runs m times

Total = n × m

In worst case: n ≈ m → n²

------------------------------------------------------------------------

### 4. Cubic Time Complexity --- O(n³)

Definition: Three nested loops.

Example:

``` python
n = 5

for i in range(n):
    for j in range(n):
        for k in range(n):
            print(i, j, k)
```

Explanation: n × n × n = n³

------------------------------------------------------------------------

### 5. Logarithmic Time Complexity --- O(log n)

Definition: Problem size reduces after each step.

Example:

``` python
n = 10

while n >= 1:
    print(n)
    n = n // 2
```

Explanation: Each step divides input by 2.

Sequence: n → n/2 → n/4 → ... → 1

------------------------------------------------------------------------

### Mathematical Derivation

n / 2\^k = 1

n = 2\^k

log(n) = k

So: O(log n)

------------------------------------------------------------------------

## 🧠 Final Summary

-   Focus on growth, not exact numbers
-   Ignore constants
-   Ignore smaller terms
-   Always consider worst case

------------------------------------------------------------------------

## ✅ Key Tip for Beginners

Ask this question:

How many times does my loop run?

That answer = Time Complexity 💡
