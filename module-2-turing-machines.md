# Module 2: Turing Machines and Computability

## Learning Objectives

- Master the formal definition and operation of Turing machines
- Understand the universal Turing machine and its significance
- Explore the halting problem and fundamental undecidability results
- Connect Turing's analysis to the Entscheidungsproblem

## 2.1 Turing's Revolutionary Approach

### The Context of Turing's Work

Alan Turing (1912-1954) approached the Entscheidungsproblem from a unique perspective, focusing on the process of human computation itself.

**Turing's Insight**: To formalize "effective method," analyze what a human computer actually does when following an algorithm.

**Key Observations**:
- Human computers work with finite symbol sets
- They can examine only finitely many symbols at once
- Their actions are determined by current state and observed symbols
- They have finite memory for intermediate states
- They can move systematically through their work

**Revolutionary Idea**: Create an abstract machine that captures the essential features of human computation.

### The Turing Machine Model

**Informal Description**: A Turing machine consists of:
- An infinite tape divided into cells, each containing a symbol
- A read/write head that can examine and modify one cell at a time
- A finite control unit that determines the machine's behavior
- A finite set of internal states

**Basic Operations**:
1. Read the symbol in the current cell
2. Write a new symbol in the current cell
3. Move the head one position left or right
4. Change to a new internal state

### Formal Definition

**Definition 2.1**: A Turing machine is a 7-tuple M = (Q, Σ, Γ, δ, q₀, qₐ, qᵣ) where:
- Q is a finite set of states
- Σ is the input alphabet (finite, not containing the blank symbol)
- Γ is the tape alphabet (finite, Σ ⊆ Γ, containing blank symbol ⊔)
- δ: Q × Γ → Q × Γ × {L, R} is the transition function
- q₀ ∈ Q is the initial state
- qₐ ∈ Q is the accept state
- qᵣ ∈ Q is the reject state (qₐ ≠ qᵣ)

**Transition Function**: δ(q, a) = (q', b, D) means:
- If in state q reading symbol a
- Write symbol b, move in direction D, and enter state q'

### Configuration and Computation

**Configuration**: A configuration describes the complete state of a Turing machine:
- Current state
- Tape contents
- Head position

**Notation**: uqv represents configuration where:
- Current state is q
- Tape contains string uv (with possible blanks)
- Head is positioned at the first symbol of v

**Computation**: A sequence of configurations C₀, C₁, C₂, ... where each Cᵢ₊₁ follows from Cᵢ by one application of the transition function.

## 2.2 Examples of Turing Machines

### Example 1: Recognizing {0ⁿ1ⁿ | n ≥ 0}

**Strategy**: Match 0s with 1s by marking them off.

**States**: {q₀, q₁, q₂, q₃, qₐ, qᵣ}

**Transition Function**:
```
δ(q₀, 0) = (q₁, X, R)    // Mark first 0
δ(q₀, Y) = (q₃, Y, R)    // Skip marked 1s
δ(q₀, ⊔) = (qₐ, ⊔, R)    // Accept empty string

δ(q₁, 0) = (q₁, 0, R)    // Scan right past 0s
δ(q₁, Y) = (q₁, Y, R)    // Scan right past marked 1s
δ(q₁, 1) = (q₂, Y, L)    // Mark first 1, go back

δ(q₂, Y) = (q₂, Y, L)    // Scan left past marked 1s
δ(q₂, 0) = (q₂, 0, L)    // Scan left past 0s
δ(q₂, X) = (q₀, X, R)    // Return to start

δ(q₃, Y) = (q₃, Y, R)    // Check all 1s marked
δ(q₃, ⊔) = (qₐ, ⊔, R)    // Accept if so
```

### Example 2: Computing f(n) = 2n

**Input**: Unary representation of n (n+1 ones)
**Output**: Unary representation of 2n (2n+1 ones)

**Strategy**: For each input 1, write two 1s in output area.

**High-level Algorithm**:
1. Mark the leftmost unmarked 1
2. Move to output area and write two 1s
3. Return to input area
4. Repeat until all 1s processed

## 2.3 Turing-Computable Functions

### Definitions

**Definition 2.2**: A function f: ℕᵏ → ℕ is Turing-computable if there exists a Turing machine M such that:
- For input (n₁, ..., nₖ) in standard encoding
- M halts with f(n₁, ..., nₖ) in standard encoding on the tape

**Standard Encoding**: 
- Natural number n represented as 1ⁿ⁺¹ (n+1 ones)
- Multiple arguments separated by 0s: 1ⁿ¹⁺¹01ⁿ²⁺¹0...01ⁿᵏ⁺¹

**Partial Functions**: A partial function f: ℕᵏ ⇀ ℕ is Turing-computable if there exists a Turing machine M such that:
- If f(n₁, ..., nₖ) is defined, M halts with the correct output
- If f(n₁, ..., nₖ) is undefined, M does not halt

### Basic Computable Functions

**Theorem 2.1**: The following functions are Turing-computable:
1. Constant functions: f(x) = c
2. Successor function: f(x) = x + 1
3. Projection functions: f(x₁, ..., xₖ) = xᵢ
4. Addition: f(x, y) = x + y
5. Multiplication: f(x, y) = x × y

**Closure Properties**: The class of Turing-computable functions is closed under:
- Composition
- Primitive recursion
- Minimization (μ-operator)

## 2.4 The Universal Turing Machine

### Motivation

**Key Insight**: Turing machines can be encoded as finite strings, allowing one machine to simulate another.

**Gödel Numbering for Turing Machines**: Assign a unique natural number to each Turing machine based on its description.

### Construction of Universal Machine

**Input**: ⟨M⟩w where ⟨M⟩ is the encoding of machine M and w is input for M.

**Behavior**: U simulates M on input w:
- If M accepts w, then U accepts ⟨M⟩w
- If M rejects w, then U rejects ⟨M⟩w  
- If M loops on w, then U loops on ⟨M⟩w

**Implementation Strategy**:
1. Parse the encoding ⟨M⟩ to extract M's components
2. Simulate M's computation step by step
3. Maintain M's configuration on U's tape
4. Use M's transition function to determine next step

### Significance of Universality

**Theoretical Implications**:
- One machine can simulate any other machine
- Captures the notion of "general-purpose computer"
- Enables self-reference and diagonalization arguments

**Practical Implications**:
- Foundation for stored-program computers
- Basis for interpreters and virtual machines
- Theoretical model for modern computing

## 2.5 The Halting Problem

### Statement of the Problem

**Halting Problem**: Given a Turing machine M and input w, determine whether M halts on input w.

**Formal Definition**: 
HALT = {⟨M, w⟩ | M is a Turing machine that halts on input w}

**Question**: Is HALT decidable? That is, is there a Turing machine that decides HALT?

### Turing's Proof of Undecidability

**Theorem 2.2**: The halting problem is undecidable.

**Proof by Contradiction**:

1. **Assume** there exists a Turing machine H that decides HALT:
   - H(⟨M⟩, w) = "yes" if M halts on w
   - H(⟨M⟩, w) = "no" if M doesn't halt on w

2. **Construct** a new machine D using H:
   ```
   D(⟨M⟩):
     if H(⟨M⟩, ⟨M⟩) = "yes":
       loop forever
     else:
       halt
   ```

3. **Consider** what happens when D runs on its own encoding ⟨D⟩:
   - If D halts on ⟨D⟩, then H(⟨D⟩, ⟨D⟩) = "yes", so D loops forever
   - If D doesn't halt on ⟨D⟩, then H(⟨D⟩, ⟨D⟩) = "no", so D halts

4. **Contradiction**: D both halts and doesn't halt on ⟨D⟩.

5. **Conclusion**: No such machine H can exist.

### Implications

**Fundamental Limitation**: There are problems that cannot be solved algorithmically, no matter how clever the algorithm or how powerful the computer.

**Self-Reference**: The proof uses diagonalization and self-reference, similar to Gödel's incompleteness theorems.

**Universality Connection**: The undecidability relies on the existence of a universal Turing machine.

## 2.6 The Entscheidungsproblem

### Turing's Solution

**Theorem 2.3**: The Entscheidungsproblem is undecidable.

**Proof Strategy**: Reduce the halting problem to the Entscheidungsproblem.

**Key Steps**:
1. For any Turing machine M and input w, construct a first-order formula φₘ,w
2. Show that φₘ,w is valid if and only if M halts on w
3. If the Entscheidungsproblem were decidable, we could decide the halting problem
4. Since the halting problem is undecidable, so is the Entscheidungsproblem

### Historical Impact

**End of Hilbert's Dream**: Turing's result showed that Hilbert's vision of completely mechanizing mathematics was impossible.

**Birth of Computer Science**: Turing's work laid the theoretical foundation for the field of computer science.

**Philosophical Implications**: Demonstrated fundamental limits to formal reasoning and mechanical computation.

## 2.7 Variations and Extensions

### Multi-Tape Turing Machines

**Definition**: Turing machines with multiple tapes, each with its own read/write head.

**Theorem 2.4**: Multi-tape Turing machines are equivalent in computational power to single-tape machines.

**Proof Idea**: Simulate k tapes on one tape by interleaving their contents.

### Non-Deterministic Turing Machines

**Definition**: Machines where the transition function may specify multiple possible next moves.

**Acceptance**: Input is accepted if any computation path leads to acceptance.

**Theorem 2.5**: Non-deterministic Turing machines recognize the same class of languages as deterministic ones.

### Turing Machines as Language Recognizers

**Decidable Languages**: L is decidable if there exists a Turing machine that halts on all inputs and accepts exactly the strings in L.

**Recognizable Languages**: L is recognizable if there exists a Turing machine that accepts exactly the strings in L (may not halt on strings not in L).

**Theorem 2.6**: A language is decidable if and only if both it and its complement are recognizable.

## Exercises

1. **Machine Construction**: Design a Turing machine that computes the function f(n) = ⌊n/2⌋.

2. **Halting Problem Variants**: Prove that the following problems are undecidable:
   - Does machine M halt on the empty string?
   - Does machine M halt on all inputs?
   - Do machines M₁ and M₂ accept the same language?

3. **Universal Machine**: Explain how a universal Turing machine can simulate a multi-tape machine.

4. **Reduction**: Show that if the halting problem were decidable, then we could solve the problem of determining whether a Turing machine accepts infinitely many strings.

5. **Church-Turing Thesis**: Discuss why Turing machines provide a convincing formalization of "effective computation."

## Further Reading

### Primary Sources
- Turing, Alan (1936). "On Computable Numbers, with an Application to the Entscheidungsproblem"
- Post, Emil (1947). "Recursive Unsolvability of a Problem of Thue"

### Modern Treatments
- Sipser, Michael (2012). *Introduction to the Theory of Computation*
- Hopcroft, John et al. (2006). *Introduction to Automata Theory, Languages, and Computation*

## Next Module

Module 3 will explore recursive functions, providing an alternative characterization of computability that preceded and complemented Turing's machine-based approach.

<!-- BEGIN ENDERTON ADDITIONS -->

## Enderton: Paraphrased Notes

Enderton presents Turing’s analysis as a reduction of effective procedures to a minimal mechanical model. The tape, head, and finite control jointly capture ‘paper‑and‑pencil’ calculation. A universal machine shows that procedures can be encoded as data, enabling diagonal arguments. From there, the halting problem exhibits a canonical limit: some questions about computations are undecidable.

### Key points (paraphrased)
- Configurations encode instantaneous machine states; transition rules drive deterministic steps.
- Encodings (Gödel-style) represent machines and inputs as finite strings or numbers.
- Universality: one machine simulates any other via its description; basis for stored‑program idea.
- Halting problem proof by contradiction/diagonalization: no total decider for arbitrary programs.
- Decidable vs. recognizable languages: total halting vs. partial acceptance.
- Variations (multi‑tape, nondeterministic) preserve computability power though not efficiency.

### Selected quotations (Enderton)
> “Turing’s article introduced what are now called “Turing machines.” (1936 was also the year in which The Journal of Symbolic Logicbegan publication, under the leadership of Alonzo Church and others.” (Enderton, p. 5)
> “This makes it possible to get fairly quickly to core results in computability theory, such as the unsolvability of the halting problem.” (Enderton, p. 6)
> “(The alternative phrase, “recursive partial function,” is kept in the back- ground.) The interplay between the approaches of Chapters 2 and 3 yields proofs of such basic results as the unsolvability of the halting problem.” (Enderton, p. 6)
> “In other words, is the set of true sentences about the integers decidable?” (Enderton, p. 7)
> “(We will see later that the answer is negative.) Or for a simpler example, the set of prime numbers is certainly a decidable set.” (Enderton, p. 7)
> “Simpler still, the set of even integers is decidable.” (Enderton, p. 7)

### Reference
Enderton, H. Computability Theory. [Course text PDF].

<!-- END ENDERTON ADDITIONS -->
