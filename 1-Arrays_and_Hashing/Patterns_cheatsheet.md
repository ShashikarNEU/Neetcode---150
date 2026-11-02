# Arrays & Hashing — Quick Revision

For each problem: **Method → Pitfalls & edge cases → TC / SC.**
`n` = array length, `m` = no. of strings, `k` = avg string length.

---

## 1. Contains Duplicate (217)
**Method:** Hash set. Walk the array → if num is already in the set, return True. Else add it.

**Pitfalls & edge cases:**
- `[]` or one element → False (loop never finds anything, falls to `return False`).
- One-liner `len(set(nums)) != len(nums)` works, but the loop can stop early at the first dup.

**TC:** O(n) | **SC:** O(n)

---

## 2. Valid Anagram (242)
**Method:** Count letters of both strings (`[0]*26` or dict) and compare the counts.

**Pitfalls & edge cases:**
- **Check `len(s) != len(t)` first** → instant False.
- Compare **counts**, not just which letters appear (`"aacc"` vs `"ccac"` have the same letters, different counts).
- Uppercase / unicode → `ord(c) - ord('a')` breaks. Use a dict / `Counter`.

**TC:** O(n) | **SC:** O(1) — only 26 letters

---

## 3. Two Sum (1)
**Method:** Hash map `{num: index}`. For each num, check if `target - num` is in the map. If yes → answer.

**Pitfalls & edge cases:**
- **Check first, insert after.** Otherwise `[3,2,4]`, target 6 returns `[0,0]` (uses 3 twice).
- `[3,3]`, target 6 → works because you check before overwriting.
- **Don't sort** — sorting loses the original indices you must return.

**TC:** O(n) | **SC:** O(n)

---

## 4. Group Anagrams (49)
**Method:** `defaultdict(list)`. Key = `tuple` of 26 letter counts. Append each word under its key.

**Pitfalls & edge cases:**
- **List can't be a dict key** → convert to `tuple`.
- `[""]` → `[[""]]` (empty string's key is all zeros — still valid).
- Sorting each word as key also works but is slower: O(m · k log k).

**TC:** O(m · k) | **SC:** O(m · k)

---

## 5. Top K Frequent Elements (347)
**Method:** Count freq → bucket array where **index = count**, value = list of nums. Read buckets from the back until you have k.

**Pitfalls & edge cases:**
- **Bucket size = `n + 1`.** If all nums are the same (`[1,1,1]`), count = n → index n must exist.
- Build buckets with `[[] for _ in range(n+1)]`, **not** `[[]] * (n+1)` (that's one shared list).
- Many nums can share a count → each bucket is a list.

**TC:** O(n) | **SC:** O(n)  _(heap way: O(n log k))_

---

## 6. Encode and Decode Strings (271)
**Method:** Encode each string as `len + "#" + str`. Decode: read digits until `#`, then slice exactly `len` chars and jump.

**Pitfalls & edge cases:**
- A plain separator (`,` `/` space) **fails** if the string itself contains it. Length prefix avoids this.
- `#` or digits inside a string (`"a#b"`, `"12ab"`) → fine, you jump by length, never search.
- Length ≥ 10 → read **all** digits until `#`, not just one char.
- Empty strings `["",""]` → `"0#0#"`. Empty list → `""` → `[]`.

**TC:** O(n) | **SC:** O(n)  _(n = total chars)_

---

## 7. Product of Array Except Self (238)
**Method:** `res[i] = (product of all left of i) × (product of all right of i)`. Pass 1 left→right fills prefix, pass 2 right→left multiplies in postfix.

**Pitfalls & edge cases:**
- **No division** (not allowed, and breaks on zeros).
- Boundaries: nothing on the left of `i=0` / right of `i=n-1` → use `1`. In Python, `nums[-1]` silently wraps — wrong answer, no crash.
- Zeros handled automatically (one zero → only that index is non-zero; two zeros → all zeros).

**TC:** O(n) | **SC:** O(1) extra (output array not counted) — O(n) if you use separate prefix/postfix arrays

---

## 8. Valid Sudoku (36)
**Method:** 3 `defaultdict(set)`: `rows[r]`, `cols[c]`, `boxes[(r//3, c//3)]`. One pass — if digit already in any set → False.

**Pitfalls & edge cases:**
- **Skip `.`** cells, else the 2nd dot looks like a duplicate.
- Box key uses **`//`, not `%`**. `%` runs fine but gives wrong answers.
- Only check the rules — valid ≠ solvable. Don't try to solve.

**TC:** O(1) (fixed 9×9 = 81 cells) | **SC:** O(1)

---

## 9. Longest Consecutive Sequence (128)
**Method:** Put nums in a set. A num is a **start** only if `num - 1` is not in the set. From each start, count up `num+1, num+2…`.

**Pitfalls & edge cases:**
- **Skip non-starts** (`num - 1` exists) → that's what keeps it O(n).
- **Loop over the set, not the array** — duplicates in the array would redo the same walk.
- `[]` → 0. Init `longest = 0`, not `-inf`.
- `[5,5,5]` → 1, not 3.
- Don't sort — that's O(n log n).

**TC:** O(n) | **SC:** O(n)

---

## Edge cases to check in EVERY array problem
1. Empty input / single element.
2. Duplicates — do they change the answer?
3. Negatives and zeros (zeros break division).
4. All elements the same.
5. `i-1` / `i+1` at the boundaries (Python `-1` wraps silently).
6. Can I modify the input? Is output space counted?
