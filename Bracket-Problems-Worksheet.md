# Balanced Brackets and Stack Problems: Practice Worksheet

A set of 32 problems built around one core idea: **using a stack to match brackets**. Work through them in order, from the basic checker to expression parsing.

**Example strings:** `[{({{}})}]` is balanced. `{[])}{{}]]]` is not.

## How to use this worksheet

1. Solve the problems in order. Each section builds on the one before it.
2. Tick the box when you have solved a problem on your own.
3. Write your own test cases first, then code.
4. Always test: an empty string, a closing bracket first, an opening bracket last, and mismatched types such as `(]`.

> Level is a suggested difficulty. "LC" means LeetCode, "HR" means HackerRank, "GfG" means GeeksforGeeks.

---

## Core idea

**Rule of thumb:** a closing bracket must match the most recent unmatched opening bracket (last in, first out). At the end the stack must be empty.

---

## 1. Classic / core

| Done | # | Problem | Source | Level |
|:---:|:-:|---------|--------|-------|
| [ ] | 1 | Valid Parentheses | LC 20 | Easy |
| [ ] | 2 | Balanced Brackets | HR | Easy |
| [ ] | 3 | Check for balanced parentheses in an expression | GfG | Easy |
| [ ] | 4 | Balanced parentheses with only one type of bracket `()` | Classic | Easy |

## 2. Minimum fixes / removals

| Done | # | Problem | Source | Level |
|:---:|:-:|---------|--------|-------|
| [ ] | 5 | Minimum Remove to Make Valid Parentheses | LC 1249 | Medium |
| [ ] | 6 | Minimum Add to Make Parentheses Valid | LC 921 | Medium |
| [ ] | 7 | Minimum Number of Swaps to Make the String Balanced | LC 1963 | Medium |
| [ ] | 8 | Minimum Insertions to Balance a Parentheses String | LC 1541 | Medium |
| [ ] | 9 | Remove Invalid Parentheses (BFS / backtracking) | LC 301 | Hard |
| [ ] | 10 | Minimum bracket reversals to balance an expression | GfG | Medium |

## 3. Length / counting

| Done | # | Problem | Source | Level |
|:---:|:-:|---------|--------|-------|
| [ ] | 11 | Longest Valid Parentheses | LC 32 | Hard |
| [ ] | 12 | Maximum Nesting Depth of the Parentheses | LC 1614 | Easy |
| [ ] | 13 | Score of Parentheses | LC 856 | Medium |
| [ ] | 14 | Count balanced bracket sequences (Catalan number, DP) | Classic | Medium |
| [ ] | 15 | Number of valid parentheses substrings | Classic | Medium |

## 4. Generation

| Done | # | Problem | Source | Level |
|:---:|:-:|---------|--------|-------|
| [ ] | 16 | Generate Parentheses (backtracking) | LC 22 | Medium |
| [ ] | 17 | Different Ways to Add Parentheses | LC 241 | Medium |

## 5. Variations with wildcards / extra rules

| Done | # | Problem | Source | Level |
|:---:|:-:|---------|--------|-------|
| [ ] | 18 | Valid Parenthesis String with `*` | LC 678 | Medium |
| [ ] | 19 | Check Whether a Parentheses String Can Be Valid | LC 2116 | Medium |
| [ ] | 20 | Check if a parentheses string can be valid after replacing `?` characters | Classic | Medium |

## 6. Expression-related

| Done | # | Problem | Source | Level |
|:---:|:-:|---------|--------|-------|
| [ ] | 21 | Redundant / duplicate parentheses in an expression | GfG | Medium |
| [ ] | 22 | Evaluate infix, prefix and postfix expressions | Classic | Medium |
| [ ] | 23 | Basic Calculator I and II | LC 224, 227 | Hard / Medium |
| [ ] | 24 | Decode String, e.g. `3[a2[c]]` | LC 394 | Medium |
| [ ] | 25 | Reverse Substrings Between Each Pair of Parentheses | LC 1190 | Medium |
| [ ] | 26 | Remove Outermost Parentheses | LC 1021 | Easy |
| [ ] | 27 | Brace Expansion / Parse Lisp Expression type problems | LC 1096, 736 | Hard |
| [ ] | 28 | Check if an XML/HTML tag sequence is well-formed | Classic | Medium |

## 7. Stack design variants

| Done | # | Problem | Source | Level |
|:---:|:-:|---------|--------|-------|
| [ ] | 29 | Find the index of the matching closing bracket for a given opening bracket | GfG | Easy |
| [ ] | 30 | Print the matching bracket pairs and their positions | Classic | Easy |
| [ ] | 31 | Check for balanced brackets using recursion | Classic | Medium |
| [ ] | 32 | Check balanced brackets in O(1) extra space (counter-based, one bracket type only) | Classic | Easy |

---

## Practice test cases

Use these on problems 1 to 4 and as a starting point for the others.

| Input | Balanced? |
|-------|:---------:|
| `[{({{}})}]` | Yes |
| `()[]{}` | Yes |
| `` (empty string) | Yes |
| `{[])}{{}]]]` | No |
| `(]` | No |
| `((` | No |
| `())` | No |
| `)(` | No |

## Suggested study order

1. Problems 1 to 4: master the basic stack check.
2. Problems 12, 26, 29, 30: simple stack or counter variations.
3. Problems 5, 6, 7, 8, 10: fixing unbalanced strings.
4. Problems 11, 13, 18, 19: harder logic on the same idea.
5. Problems 16, 17, 9, 14: backtracking and DP.
6. Problems 21 to 28: expression parsing.

## Reflection questions

1. Why is a stack the right structure for bracket matching, and not a queue?
2. When can a single counter replace the stack, and when can it not?
3. What are the time and space complexities of your solution, and can you improve them?
4. Which edge case broke your first attempt?
