# Module 3: Recursive Functions

## Learning Objectives

- Master the hierarchy of recursive function classes
- Understand primitive recursive functions and their limitations
- Explore general recursive functions and the μ-operator
- Analyze the Ackermann function and non-primitive recursive examples

## 3.1 The Primitive Recursive Functions

### Historical Development

The study of recursive functions emerged from attempts to formalize the notion of "constructive" or "effective" mathematical procedures, predating Turing's work by several years.

**Key Contributors**:
- **Dedekind (1888)**: Set-theoretic foundation for recursive definitions
- **Skolem (1923)**: First systematic study of primitive recursion
- **Gödel (1931)**: Precise mathematical definition for incompleteness theorems
- **Péter (1932)**: Extensive development and the term "primitive recursive"

### Formal Definition

**Definition 3.1**: The class of primitive recursive functions is the smallest class containing the basic functions and closed under composition and primitive recursion.

**Basic Functions**:
1. **Zero function**: Z(x) = 0
2. **Successor function**: S(x) = x + 1  
3. **Projection functions**: Pᵢⁿ(x₁, ..., xₙ) = xᵢ (for 1 ≤ i ≤ n)

**Composition**: If g is k-ary and h₁, ..., hₖ are n-ary primitive recursive functions, then f defined by:
f(x₁, ..., xₙ) = g(h₁(x₁, ..., xₙ), ..., hₖ(x₁, ..., xₙ))
is primitive recursive.

**Primitive Recursion**: If g is n-ary and h is (n+2)-ary primitive recursive functions, then f defined by:
- f(0, x₁, ..., xₙ) = g(x₁, ..., xₙ)
- f(y+1, x₁, ..., xₙ) = h(y, f(y, x₁, ..., xₙ), x₁, ..., xₙ)
is primitive recursive.

### Examples of Primitive Recursive Functions

**Addition**:
```
add(0, y) = y                    [using projection P₁¹]
add(x+1, y) = S(add(x, y))      [using successor and projection]
```

**Multiplication**:
```
mult(0, y) = 0                   [using zero function]
mult(x+1, y) = add(mult(x, y), y) [using addition]
```

**Exponentiation**:
```
exp(0, y) = 1                    [constant function S(Z(y))]
exp(x+1, y) = mult(exp(x, y), y) [using multiplication]
```

**Factorial**:
```
fact(0) = 1
fact(x+1) = mult(S(x), fact(x))
```

**Predecessor** (modified):
```
pred(0) = 0
pred(x+1) = x
```

**Subtraction** (modified):
```
sub(x, 0) = x
sub(x, y+1) = pred(sub(x, y))
```
Note: sub(x, y) = max(0, x - y)

### Primitive Recursive Relations

**Definition 3.2**: A relation R(x₁, ..., xₙ) is primitive recursive if its characteristic function χᵣ is primitive recursive, where:
χᵣ(x₁, ..., xₙ) = 1 if R(x₁, ..., xₙ) holds, 0 otherwise.

**Examples**:
- **Equality**: eq(x, y) = 1 if x = y, 0 otherwise
- **Less than**: lt(x, y) = 1 if x < y, 0 otherwise  
- **Divisibility**: div(x, y) = 1 if x divides y, 0 otherwise
- **Primality**: prime(x) = 1 if x is prime, 0 otherwise

### Closure Properties

**Theorem 3.1**: The primitive recursive functions are closed under:

1. **Boolean Operations**: If P and Q are primitive recursive relations, then so are:
   - ¬P (negation)
   - P ∧ Q (conjunction)
   - P ∨ Q (disjunction)

2. **Bounded Quantification**: If R(x, y₁, ..., yₙ) is primitive recursive, then so are:
   - ∀x ≤ z R(x, y₁, ..., yₙ)
   - ∃x ≤ z R(x, y₁, ..., yₙ)

3. **Bounded Minimization**: If R(x, y₁, ..., yₙ) is primitive recursive, then:
   μx ≤ z R(x, y₁, ..., yₙ) is primitive recursive
   (the least x ≤ z such that R(x, y₁, ..., yₙ), or z+1 if none exists)

4. **Course-of-Values Recursion**: Functions defined using all previous values rather than just the immediate predecessor.

## 3.2 The Ackermann Function

### Motivation for Non-Primitive Recursive Functions

By the early 1930s, it was natural to ask whether all effectively computable functions are primitive recursive.

**Wilhelm Ackermann (1928)** provided a negative answer by constructing a function that is:
- Effectively computable (terminates for all inputs)
- Grows faster than any primitive recursive function
- Not definable by primitive recursion

### Definition of the Ackermann Function

**Original Ackermann Function** (3-argument version):
```
A(0, y, z) = z + 1
A(1, 0, z) = z
A(1, y+1, z) = A(1, y, A(1, y+1, z))
A(x+1, 0, z) = A(x, 1, z)
A(x+1, y+1, z) = A(x, A(x+1, y, z), z)
```

**Modern 2-argument Version** (Péter-Robinson):
```
A(0, n) = n + 1
A(m+1, 0) = A(m, 1)  
A(m+1, n+1) = A(m, A(m+1, n))
```

### Properties of the Ackermann Function

**Growth Rate**: The Ackermann function grows extremely rapidly:
- A(0, n) = n + 1 (successor)
- A(1, n) = n + 2 (addition)
- A(2, n) = 2n + 3 (multiplication)
- A(3, n) = 2^(n+3) - 3 (exponentiation)
- A(4, n) = 2^2^...^2 - 3 (tower of 2s, n+3 high)

**Computability**: Despite its rapid growth, A(m, n) is computable:
- The recursion always terminates
- Each recursive call decreases either m or the pair (m, n) lexicographically

**Non-Primitive Recursiveness**:

**Theorem 3.2**: The Ackermann function is not primitive recursive.

**Proof Idea**: 
1. Show that A(m, n) eventually dominates any primitive recursive function
2. If A were primitive recursive, it would dominate itself (contradiction)
3. Use the fact that primitive recursive functions have bounded growth rates

### Significance

**Theoretical Impact**:
- Demonstrated limitations of primitive recursion
- Motivated search for more general recursive schemes
- Provided concrete example of hierarchy in computational complexity

**Practical Applications**:
- Appears in analysis of algorithms (inverse Ackermann function)
- Used in complexity theory and proof theory
- Benchmark for testing computational systems

## 3.3 General Recursive Functions

### Herbrand-Gödel Approach

**Jacques Herbrand (1930)** and **Kurt Gödel (1934)** independently developed a more general notion of recursive function.

**Key Idea**: Define functions through systems of equations that may not follow the primitive recursion pattern.

**Example System**:
```
φ(0) = 0
ψ(x) = φ(x) + 1
φ(x+1) = ψ(x) + 1
```

This system has the unique solution φ(x) = 2x, ψ(x) = 2x + 1.

### Formal Definition

**Definition 3.3**: A function f is general recursive if there exists a system of equations E such that:
1. E has a unique solution for f
2. For any input, the value f(x) can be computed by deriving the equation f(x) = n from E using substitution and replacement rules

**Derivation Rules**:
- Substitute numerals for variables
- Replace equals by equals (if φ(a) = b is derived, replace φ(a) with b)

### The μ-Operator (Minimization)

**Definition 3.4**: The μ-operator (unbounded minimization) is defined as:
μy[R(x₁, ..., xₙ, y)] = the least y such that R(x₁, ..., xₙ, y) holds

**Partial Function**: If no such y exists, the function is undefined.

**Example**: The division function can be defined using minimization:
div(x, y) = μz[mult(y, z) = x ∨ mult(y, z+1) > x]

### Partial Recursive Functions

**Definition 3.5**: The class of partial recursive functions is the smallest class containing:
- Basic functions (zero, successor, projections)
- Closed under composition, primitive recursion, and minimization

**Total Recursive Functions**: Partial recursive functions that are defined for all inputs.

**Theorem 3.3**: A function is general recursive (in Herbrand-Gödel sense) if and only if it is total recursive.

## 3.4 Examples and Applications

### Computing with μ-Operator

**Square Root**:
```
sqrt(x) = μy[y² ≤ x < (y+1)²]
```

**Quotient**:
```
quot(x, y) = μz[y·z ≤ x < y·(z+1)]
```

**Prime Testing**:
```
isprime(x) = μy ≤ 1[∀z ≤ x(z = 1 ∨ z = x ∨ ¬divides(z, x))]
```

### Gödel's β-Function

**Problem**: How to handle sequences in recursive function theory?

**Gödel's Solution**: The β-function allows encoding finite sequences as single numbers.

**Theorem 3.4** (Gödel β-function): There exists a primitive recursive function β such that for any finite sequence a₀, a₁, ..., aₙ, there exist numbers b and c such that:
β(b, c, i) = aᵢ for all i ≤ n

**Applications**:
- Enables course-of-values recursion
- Allows simulation of multiple variables
- Essential for proving equivalence with Turing machines

### Primitive Recursive vs. General Recursive

**Primitive Recursive Functions**:
- Always terminate
- Have predictable growth bounds
- Correspond to "elementary" computations
- Include most functions used in everyday mathematics

**General Recursive Functions**:
- May not terminate (partial functions)
- Can grow arbitrarily fast
- Include all effectively computable functions
- Capture the full power of algorithmic computation

## 3.5 Normal Form Theorems

### Kleene's Normal Form Theorem

**Theorem 3.5** (Kleene Normal Form): Every partial recursive function φ can be written in the form:
φ(x) = U(μy[T(e, x, y)])

where:
- e is an index (Gödel number) for φ
- T is a primitive recursive predicate
- U is a primitive recursive function

**Significance**:
- Provides canonical form for all recursive functions
- Enables systematic enumeration of recursive functions
- Foundation for recursion theory and computability

### The s-m-n Theorem

**Theorem 3.6** (s-m-n Theorem): There exists a primitive recursive function s such that:
φₛ₍ₑ,ₓ₎(y) = φₑ(x, y)

**Interpretation**: 
- Allows "partial application" of recursive functions
- Enables treating programs as data
- Foundation for self-reference and fixed-point theorems

## Exercises

1. **Primitive Recursion**: Define the following functions by primitive recursion:
   - gcd(x, y): greatest common divisor
   - fib(n): nth Fibonacci number
   - sum(n): sum of first n natural numbers

2. **Ackermann Function**: Compute A(3, 2) and A(2, 4) step by step.

3. **μ-Operator**: Use the μ-operator to define:
   - log₂(x): floor of logarithm base 2
   - nextprime(x): smallest prime greater than x

4. **Non-Primitive Recursive**: Prove that the function f(x) = A(x, x) is not primitive recursive.

5. **Closure Properties**: Show that the primitive recursive functions are closed under:
   - Finite summation: Σᵢ₌₀ˣ f(i, y)
   - Finite product: Πᵢ₌₀ˣ f(i, y)

## Further Reading

### Primary Sources
- Gödel, Kurt (1931). "On Formally Undecidable Propositions"
- Péter, Rózsa (1967). *Recursive Functions*
- Kleene, Stephen (1936). "General Recursive Functions of Natural Numbers"

### Modern Treatments
- Rogers, Hartley (1967). *Theory of Recursive Functions and Effective Computability*
- Odifreddi, Piergiorgio (1989). *Classical Recursion Theory*

## Next Module

Module 4 will explore the Church-Turing thesis, examining the equivalence between different models of computation and the philosophical implications of this fundamental principle.

<!-- BEGIN ENDERTON ADDITIONS -->

## Enderton: Paraphrased Notes

Enderton develops recursion theory as a function‑theoretic counterpart to Turing machines. Primitive recursion organizes a wide class of total, well‑behaved functions, while unbounded minimization (μ) unlocks partiality and full computational power. Kleene’s normal form and s‑m‑n theorem establish a calculus of programs and indices, explaining self‑reference and parameterization.

### Key points (paraphrased)
- Basic building blocks: zero, successor, projections; closure under composition and primitive recursion.
- Ackermann function as a canonical non‑primitive recursive but computable example.
- μ‑operator introduces search and potential non‑termination: partial recursive functions.
- Equivalence with Turing computability via effective encodings of configurations and steps.
- Kleene normal form: every partial recursive function has a uniform representation U(μy T(e,x,y)).
- s‑m‑n theorem formalizes ‘currying’/specialization, treating code as manipulable data.

### Selected quotations (Enderton)
> “And x ∈K ⇔⟨x,x⟩∈ H.) Kleene’s theorem: A set (or a relation) is decidable if and only if both it and its complement are semidecidable.” (Enderton, p. 15)
> “The Computability Concept 19 Postponing the matter of search, we deﬁne a function to be primitive recursive if it can be built up from zero, successor, and projection functions by the use of compo- sition and primitive recursion.” (Enderton, p. 25)
> “(See the beginning of Chapter 2 for some examples.) In other words, the class of primitive recursive functions is the smallest class that includes our initial functions and is closed under composition and primitive recursion.” (Enderton, p. 25)
> “We say that a k-ary relation R on N is primitive recursive if its characteristic func- tion is primitive recursive.” (Enderton, p. 25)
> “One can then show that a great many of the common functions on N are primitive recursive: addition, multiplication, ...” (Enderton, p. 25)
> “Chapter 2 will carry out the project of showing that many functions are primitive recursive.” (Enderton, p. 25)

### Reference
Enderton, H. Computability Theory. [Course text PDF].

<!-- END ENDERTON ADDITIONS -->
