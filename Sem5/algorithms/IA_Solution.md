# Assignment for IA — AADS (2026-27)

**Text:** X = abababc (n = 7) · **Pattern:** P = ababc (m = 5) · 0-indexed

---

## Q1. Brute-Force String Matching [3 marks]

### 1a. Alignments and comparisons

Alignment s = 0:

| index: | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| X (from 0) | a | b | a | b | a |
| P | a | b | a | b | c |
| result | ✓ | ✓ | ✓ | ✓ | ✗ |

5 comparisons, first mismatch at P[4] (c vs a). No match, shift to s = 1.

Alignment s = 1:

| index: | 0 |
|---|---|
| X (from 1) | b |
| P | a |
| result | ✗ |

1 comparison, first mismatch at P[0] (a vs b). No match, shift to s = 2.

Alignment s = 2:

| index: | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| X (from 2) | a | b | a | b | c |
| P | a | b | a | b | c |
| result | ✓ | ✓ | ✓ | ✓ | ✓ |

5 comparisons, all match.

**P occurs in X at starting position s = 2 (X[2..6] = ababc).**

### 1b. Total comparisons

5 + 1 + 5 = **11 character comparisons**

### 1c. Worst-case running time

O((n − m + 1) × m) = **O(nm)** — e.g. X = aaa…ab, P = aa…ab, where each alignment scans nearly all of P.

---

## Q2. KMP Algorithm [5 marks]

### 2a. Failure function for P = ababc

failure[i] = length of the longest proper prefix of P[0..i] that is also a suffix of P[0..i].

- i = 0: P[0] = a → no proper prefix-suffix → 0
- i = 1: "ab" → prefixes {a}, suffixes {b} → 0
- i = 2: "aba" → prefix "a" = suffix "a" (len 1) → 1
- i = 3: "abab" → prefix "ab" = suffix "ab" (len 2) → 2
- i = 4: "ababc" → no prefix equals a suffix → 0

**Failure function: f = [0, 0, 1, 2, 0]**

### 2b. Search trace on X = abababc

| # | text index i | pattern index q | X[i] vs P[q] | result | action |
|---|---|---|---|---|---|
| 1 | 0 | 0 | a vs a | match | q = 1, i = 1 |
| 2 | 1 | 1 | b vs b | match | q = 2, i = 2 |
| 3 | 2 | 2 | a vs a | match | q = 3, i = 3 |
| 4 | 3 | 3 | b vs b | match | q = 4, i = 4 |
| 5 | 4 | 4 | a vs c | mismatch | q = f[3] = 2 (i stays 4) |
| 6 | 4 | 2 | a vs a | match | q = 3, i = 5 |
| 7 | 5 | 3 | b vs b | match | q = 4, i = 6 |
| 8 | 6 | 4 | c vs c | match | q = 5 = m → **found at i − m = 2** |

**P occurs in X at starting position 2.**

### 2c. Total comparisons in the search

**8 character comparisons** (steps 1–8 above; failure-function computation excluded).

### 2d. Complexity

- Failure function: **O(m)**
- Search: **O(n)** worst case → **O(n + m)** overall

---

## Q3. Compressed Suffix Trie for X$ [5 marks]

X$ = abababc$ (8 characters, indices 0..7).

Suffixes sorted lexicographically:

| pos | suffix |
|---|---|
| 7 | $ |
| 0 | abababc$ |
| 2 | ababc$ |
| 4 | abc$ |
| 1 | bababc$ |
| 3 | babc$ |
| 5 | bc$ |
| 6 | c$ |

### 3a. Compressed suffix trie and search for P

Structure (root at top; edge labels as substrings of X$):

```
                 root
        ┌────┬─────┴──────┬──────┐
        $    ab           b      c$
        │    │            │      │
      (7)    D            F    (6)
            ┌┴─────┐      ┌┴─────┐
           ab      c$    ab     c$
            │      │      │      │
            C    (4)      E    (5)
          ┌─┴───┐       ┌─┴───┐
        abc$    c$     abc$   c$
         │      │       │     │
        (0)    (2)     (1)   (3)
```

Edges (labels as index pairs into X$):

- root → 7: "$" (7,7); root → D: "ab" (0,1); root → F: "b" (1,1); root → 6: "c$" (6,7)
- D → C: "ab" (2,3); D → 4: "c$" (4,5)
- C → 0: "abc$" (4,7); C → 2: "c$" (6,7)
- F → E: "ab" (2,3); F → 5: "c$" (6,7)
- E → 1: "abc$" (4,7); E → 3: "c$" (6,7)

**Search for P = ababc:** root edge "ab" matches P[0..1] (2 comparisons) → node D; edge "ab" matches P[2..3] (2 comparisons) → node C; edge "c$" — first char 'c' matches P[4] (1 comparison) → leaf 2.

**Found: leaf = 2 → occurrence at position 2. Total comparisons = 2 + 2 + 1 = 5.**

### 3b. Node and edge counts (compressed trie)

- **Nodes: 13** (root + 4 internal: D, C, F, E + 8 leaves: 0..7)
- **Edges: 12** (root 4 + D 2 + C 2 + F 2 + E 2)
- (tree property: edges = nodes − 1 = 12 ✓)

### 3c. Node and edge counts (uncompressed standard suffix trie)

Counting distinct prefixes of the 8 suffixes:

| suffix | new prefixes added |
|---|---|
| $ | $ → 1 |
| abababc$ | a, ab, aba, abab, ababa, ababab, abababc, abababc$ → 8 |
| ababc$ | ababc, ababc$ → 2 |
| abc$ | abc, abc$ → 2 |
| bababc$ | b, ba, bab, baba, babab, bababc, bababc$ → 7 |
| babc$ | babc, babc$ → 2 |
| bc$ | bc, bc$ → 2 |
| c$ | c, c$ → 2 |

- **Nodes: 26**
- **Edges: 25** (nodes − 1)

---

## Q4. Comparison of Approaches [3 marks]

### 4a. Many patterns, same text

The **suffix trie/tree (or suffix array)** is more suitable. Processing the text once into the structure (preprocessing cost O(n)) lets every pattern be searched in O(m) by following the trie path. KMP would need O(m) preprocessing **per pattern** and an O(n) scan per pattern, so for k patterns: suffix trie total ≈ O(n + km) vs KMP ≈ O(k(n + m)). When the text is large and shared, building it once and reusing it is the win.

**Role of preprocessing:** the text is preprocessed once into an index (suffix trie/array) so pattern searches become proportional to pattern length, not text length.

### 4b. Least preprocessing of the text

**Brute force** — it performs no preprocessing at all; it directly compares at every shift.

### 4c. Text changes frequently, pattern fixed

**KMP.** Assumptions: one fixed pattern, and text updates are arbitrary (any position can change). The pattern is preprocessed once (O(m), amortised), and each search is O(n) on the current text. The suffix trie is built on the *text*, so every text modification would force an expensive rebuild (or complex online maintenance), making it the costly choice here. Brute force avoids preprocessing but runs O(nm) per search, worse than KMP's guaranteed O(n)

---

*End of assignment. All final answers highlighted: Q1 occurrence at position 2, 11 comparisons, O(nm); Q2 f=[0,0,1,2,0], 8 comparisons, O(n)+O(m); Q3 13 nodes/12 edges compressed, 26 nodes/25 edges uncompressed, 5 search comparisons; Q4 suffix trie / brute force / KMP.*