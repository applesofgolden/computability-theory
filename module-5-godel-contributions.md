# Module 5: Gödel's Contributions and Arithmetization

## Learning Objectives

- Understand Gödel numbering and arithmetization of syntax
- Explore the computational content of Gödel's incompleteness theorems
- Master representability and recursive definability in arithmetic
- Connect Gödel's work to modern computability theory

## 5.1 Gödel's Revolutionary Approach

### The Context of Gödel's Work

**Kurt Gödel (1906-1978)** transformed our understanding of formal systems and computation through his incompleteness theorems (1931).

**Hilbert's Program Revisited**: Gödel's work directly addressed Hilbert's goals:
- Prove consistency of arithmetic using finitary methods
- Establish completeness of formal systems
- Develop decision procedures for mathematical truth

**Gödel's Strategy**: Instead of working within formal systems, study them from the outside using arithmetic.

### The Arithmetization Insight

**Key Idea**: Encode syntactic objects (formulas, proofs) as natural numbers, making syntax amenable to mathematical analysis.

**Revolutionary Consequences**:
- Formal systems can "talk about" themselves
- Metamathematical concepts become mathematical objects
- Self-reference becomes possible within arithmetic

**Historical Impact**: Established the foundation for theoretical computer science and computability theory.

## 5.2 Gödel Numbering

### Basic Encoding Scheme

**Primitive Symbols**: Assign unique numbers to basic symbols of formal arithmetic.

**Example Assignment**:
```
0 → 1        ¬ → 7        ∀ → 13
S → 2        ∧ → 8        ( → 14  
+ → 3        ∨ → 9        ) → 15
× → 4        → → 10       , → 16
= → 5        ↔ → 11       
' → 6        ∃ → 12       
```

**Variables**: vₙ gets number 17 + n

**Formulas**: Use prime factorization to encode sequences.

### Sequence Encoding

**Definition 5.1**: For a sequence (a₁, a₂, ..., aₙ), its Gödel number is:
⌜a₁, a₂, ..., aₙ⌝ = 2^a₁ × 3^a₂ × 5^a₃ × ... × pₙ^aₙ

where pₙ is the nth prime number.

**Example**: The formula "0 = 0" becomes:
- Symbol sequence: 0, =, 0
- Number sequence: 1, 5, 1  
- Gödel number: 2¹ × 3⁵ × 5¹ = 2 × 243 × 5 = 2430

**Unique Decodability**: By the fundamental theorem of arithmetic, every natural number has a unique prime factorization, ensuring unique decodability.

### Properties of Gödel Numbering

**Effective Encoding**: There is an algorithm to compute the Gödel number of any syntactic object.

**Effective Decoding**: There is an algorithm to recover the syntactic object from its Gödel number.

**Compositional**: The Gödel number of a compound expression can be computed from the Gödel numbers of its parts.

**Primitive Recursive**: Both encoding and decoding functions are primitive recursive.

## 5.3 Arithmetization of Syntax

### Syntactic Predicates

**Definition 5.2**: A syntactic property or relation is primitive recursive if its characteristic function (when applied to Gödel numbers) is primitive recursive.

**Examples of Primitive Recursive Predicates**:
- Var(x): "x is the Gödel number of a variable"
- Term(x): "x is the Gödel number of a term"  
- Form(x): "x is the Gödel number of a formula"
- Sent(x): "x is the Gödel number of a sentence"

### Substitution Function

**Subst(x, v, t)**: The Gödel number of the result of substituting term t for variable v in formula x.

**Theorem 5.1**: The substitution function is primitive recursive.

**Proof Sketch**:
1. Decode x to recover the formula structure
2. Recursively traverse the formula tree
3. Replace occurrences of variable v with term t
4. Handle variable capture by renaming bound variables
5. Encode the result as a Gödel number

### Proof Predicate

**Proof(x, y)**: "x is the Gödel number of a proof of the formula with Gödel number y"

**Components**:
1. x encodes a sequence of formulas
2. Each formula is either an axiom or follows from previous formulas by a rule of inference
3. The last formula has Gödel number y

**Theorem 5.2**: The proof predicate is primitive recursive.

**Significance**: This allows arithmetic to express "y is provable" as ∃x Proof(x, y).

## 5.4 The Incompleteness Theorems

### First Incompleteness Theorem

**Theorem 5.3** (Gödel's First Incompleteness Theorem): Any consistent formal system that is capable of expressing basic arithmetic contains true but unprovable statements.

**Proof Strategy**:
1. Construct a formula G that says "I am not provable"
2. Show that if G is provable, then the system is inconsistent
3. Show that if ¬G is provable, then the system is inconsistent
4. Conclude that G is true but unprovable (assuming consistency)

### The Gödel Sentence

**Construction**: Define a formula φ(x) that says "x is not provable":
φ(x) ≡ ¬∃y Proof(y, x)

**Diagonalization**: Let n = ⌜φ(v₁)⌝ and define:
G ≡ φ(Subst(n, 1, n̄))

**Interpretation**: G says "The formula obtained by substituting n̄ for v₁ in φ(v₁) is not provable," which is equivalent to "G is not provable."

**Self-Reference**: G is a sentence that refers to its own unprovability.

### Second Incompleteness Theorem

**Theorem 5.4** (Gödel's Second Incompleteness Theorem): No consistent formal system that includes basic arithmetic can prove its own consistency.

**Proof Idea**:
1. Formalize "the system is consistent" as Con ≡ ¬∃x Proof(x, ⌜0 ≠ 0⌝)
2. Show that the system proves G → Con
3. If the system could prove Con, it could prove G
4. But G is unprovable, so Con is unprovable

## 5.5 Representability and Definability

### Representable Relations

**Definition 5.3**: A relation R(x₁, ..., xₙ) is representable in a formal system if there exists a formula φ(v₁, ..., vₙ) such that:
- If R(a₁, ..., aₙ) holds, then φ(ā₁, ..., āₙ) is provable
- If R(a₁, ..., aₙ) doesn't hold, then ¬φ(ā₁, ..., āₙ) is provable

**Theorem 5.5**: Every primitive recursive relation is representable in Peano arithmetic.

**Proof Strategy**:
1. Show basic relations (=, <, etc.) are representable
2. Show closure under Boolean operations
3. Show closure under bounded quantification
4. Show closure under primitive recursion

### Recursive Definability

**Definition 5.4**: A relation R is recursively definable if there exists a formula φ such that for all a₁, ..., aₙ:
R(a₁, ..., aₙ) ↔ ℕ ⊨ φ(ā₁, ..., āₙ)

**Theorem 5.6**: A relation is recursively definable if and only if it is recursive (in the sense of computability theory).

**Connection to Computability**: This establishes a direct link between logical definability and computational decidability.

## 5.6 Computational Content of Incompleteness

### The Halting Problem Connection

**Observation**: Gödel's incompleteness theorems can be viewed as early undecidability results.

**Provability as Computation**: The question "Is formula φ provable?" is equivalent to "Does the proof-search algorithm halt on input φ?"

**Undecidability**: The incompleteness theorems show that provability is undecidable, anticipating Turing's halting problem.

### Recursive Unsolvability

**Theorem 5.7**: The set of Gödel numbers of provable formulas is recursively enumerable but not recursive.

**Proof**:
- **R.E.**: Systematically enumerate all possible proofs and check validity
- **Not Recursive**: If it were recursive, we could decide provability, contradicting incompleteness

**Significance**: This provides an early example of the recursive/r.e. distinction that became central to computability theory.

### Fixed Point Theorems

**Gödel's Construction**: The Gödel sentence is essentially a fixed point of the "unprovability" predicate.

**General Principle**: For any formula φ(x), there exists a sentence G such that G ↔ φ(⌜G⌝) is provable.

**Applications**:
- Incompleteness theorems
- Tarski's undefinability of truth
- Löb's theorem
- Various paradoxes and self-reference results

## 5.7 Modern Developments

### Reverse Mathematics

**Program**: Determine the logical strength required to prove mathematical theorems.

**Gödel's Contribution**: Showed that arithmetic can encode complex mathematical concepts.

**Applications**: Understanding the computational content of mathematical proofs.

### Proof Theory

**Ordinal Analysis**: Measuring the "strength" of formal systems using ordinals.

**Computational Interpretation**: Extracting algorithms from proofs.

**Gödel's Legacy**: Arithmetization techniques remain fundamental to proof theory.

### Algorithmic Information Theory

**Kolmogorov Complexity**: Uses Gödel numbering to define the complexity of finite objects.

**Incompleteness Connection**: There are true statements about Kolmogorov complexity that are unprovable.

**Chaitin's Theorem**: A modern incompleteness result using algorithmic information theory.

## 5.8 Philosophical Implications

### Limits of Formalization

**Gödel's Impact**: Showed that formal systems cannot capture all mathematical truth.

**Mechanism vs. Mind**: Raised questions about whether human mathematical insight exceeds mechanical computation.

**Platonism**: Suggested that mathematical truth transcends formal provability.

### The Nature of Mathematical Truth

**Formalist Challenge**: If not all truths are provable, what is the nature of mathematical truth?

**Constructivist Response**: Focus on constructive proofs and computational content.

**Realist Position**: Mathematical objects exist independently of formal systems.

### Computational Epistemology

**Knowledge and Computation**: What can be known through computational means?

**Effective Mathematics**: The study of mathematics using only effective methods.

**Constructive Analysis**: Developing analysis using only constructive and computational methods.

## Exercises

1. **Gödel Numbering**:
   - Compute the Gödel number of the formula ∀x(x = x)
   - Decode the number 2³ × 3⁵ × 5¹ back to a formula
   - Show that the length function is primitive recursive

2. **Arithmetization**:
   - Prove that the "is a variable" predicate is primitive recursive
   - Show that formula concatenation corresponds to a primitive recursive function
   - Define the "free variable" relation primitive recursively

3. **Incompleteness**:
   - Explain why the Gödel sentence cannot be both true and provable
   - Discuss the role of consistency in the incompleteness theorems
   - Analyze the difference between truth and provability

4. **Representability**:
   - Show that the relation x < y is representable in Peano arithmetic
   - Prove that addition is representable
   - Discuss why not all relations are representable

5. **Computational Content**:
   - Connect Gödel's work to the halting problem
   - Explain how incompleteness relates to undecidability
   - Discuss the computational interpretation of consistency

## Further Reading

### Primary Sources
- Gödel, Kurt (1931). "On Formally Undecidable Propositions"
- Gödel, Kurt (1934). "On Undecidable Propositions of Formal Mathematical Systems"

### Modern Treatments
- Smullyan, Raymond (1992). *Gödel's Incompleteness Theorems*
- Boolos, George (1993). *The Logic of Provability*
- Franzén, Torkel (2005). *Gödel's Theorem: An Incomplete Guide*

### Historical Context
- Dawson, John (1997). *Logical Dilemmas: The Life and Work of Kurt Gödel*
- Feferman, Solomon (1986). "Gödel's Life and Work"

## Next Module

Module 6 will explore advanced topics in computability theory, including algorithmic information theory, connections to other areas of mathematics, and modern developments in the field.

<!-- BEGIN ENDERTON ADDITIONS -->

## Enderton: Paraphrased Notes

Enderton highlights Gödel’s arithmetization as the decisive move: syntax becomes arithmetic, enabling formal self‑reference. The incompleteness theorems reveal intrinsic limits on derivability and, read computationally, foreshadow undecidability results like Halting.

### Key points (paraphrased)
- Gödel numbering makes formulas/proofs effectively encodable and decodable.
- Key predicates (Proof, Subst) are primitive recursive—mechanically checkable.
- First incompleteness: true but unprovable sentences in any sufficiently strong, consistent system.
- Second incompleteness: no such system proves its own consistency.
- Computational reading: provability set is r.e. but not decidable; aligns with halting phenomena.

### Selected quotations (Enderton)
> “The hope is that the reader will emerge being bilingual.) Chapter 5 connects computability theory to the G ¨odel incompleteness theorem.” (Enderton, p. 6)
> “The heart of the incompleteness theorem lies in the fact that the set of G¨odel numbers of true sentences of arithmetic is a set that is “productive” in the sense deﬁned by Emil Post.” (Enderton, p. 6)
> “In fact, one can show, under some reasonable assumptions, that upper bounds onσ(n)are provable for only ﬁnitely many n’s.” (Enderton, p. 23)
> “The class of primitive recursive functions was deﬁned by G¨odel, in his 1931 article on the incompleteness theorems in logic.” (Enderton, p. 26)
> “It states that there are computable total functions all of whose programs fail to be provably total in the system.) There is a connection here to G ¨odel’s incompleteness theorem, which we will encounter in Chapter 5.” (Enderton, p. 92)
> “The proof of the recursion theorem is very much like the argument generally used in logic to prove G¨odel’s incompleteness theorem; see Exercise 20.” (Enderton, p. 103)

### Reference
Enderton, H. Computability Theory. [Course text PDF].

<!-- END ENDERTON ADDITIONS -->
