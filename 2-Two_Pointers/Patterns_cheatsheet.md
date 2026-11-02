# Two Pointers — Quick Revision

For each problem: **Method → Pitfalls & edge cases → TC / SC.**
`n` = input size.

---

## 1. Valid Palindrome (125)
**Method:** Left pointer at start, right at end. Skip non-alphanumeric chars, compare `.lower()`. Mismatch → False, else move both inward.

**Pitfalls & edge cases:**
- Skip non-alnum with an inner `while l < r and not s[l].isalnum()` — **keep `l < r`** in it, or you run off the end.
- Compare in **lowercase** (`"A"` vs `"a"` should match).
- `""` or only symbols (`".,"`) → True.

**TC:** O(n) | **SC:** O(1) in place — O(n) if you build a cleaned string

---

## 2. Two Sum II — Sorted Array (167)
**Method:** `l = 0`, `r = n-1`. Sum too big → `r -= 1`. Too small → `l += 1`. Equal → answer.

**Pitfalls & edge cases:**
- Answer is **1-indexed** → return `[l+1, r+1]`.
- Loop is `while l < r` (can't use the same element twice).

**TC:** O(n) | **SC:** O(1)

---

## 3. Three Sum (15)
**Method:** Sort. For each `i`, run Two Sum II on `i+1 … n-1` looking for `nums[i] + nums[l] + nums[r] == 0`.

**Way 1 — Set (easy):** add each triplet as a `tuple` to a `set`, the set removes duplicates for you.
- **TC:** O(n²) | **SC:** O(k) — k = no. of unique triplets in the set

**Way 2 — 2 `if` conditions to skip duplicates (optimal):** no set needed.
1. Outer loop: `if i > 0 and nums[i] == nums[i-1]: continue` → don't redo the same `i`.
2. After finding a triplet (sum == 0): move both pointers, then `while l < r and nums[l] == nums[l-1]: l += 1`.
- **TC:** O(n²) | **SC:** O(1) (ignoring sort + output)

**Pitfalls & edge cases:**
- **Forgetting about duplicates** — this is THE trap. Without a set or the 2 skip conditions you get repeated triplets.
- Only skip dupes where you **add to the result** (sum == 0). For sum < 0 / > 0 nothing is added, so dupes don't matter.
- Must **sort first** — the two-pointer moves only work on a sorted array.
- Outer skip is `nums[i] == nums[i-1]` (compare with previous), **not** `nums[i+1]` — that would skip valid triplets like `[-1,-1,2]`.
- `[0,0,0,0]` → `[[0,0,0]]` only once.
- Set way: lists can't go in a set → store as `tuple`.

---

## 4. Container With Most Water (11)
**Method:** `l = 0`, `r = n-1`. Area = `min(h[l], h[r]) * (r - l)`. Track max. **Move the shorter wall** inward.

**Pitfalls & edge cases:**
- Width is `r - l`, not `r - l + 1`.
- Moving the taller wall can never help — water is capped by the shorter one.
- Equal heights → moving either one is fine.

**TC:** O(n) | **SC:** O(1)

---

## 5. Trapping Rain Water (42)
**Method:** Water at `i` = `min(maxLeft, maxRight) - height[i]`.
Two pointers at both ends + `leftMax`, `rightMax`. Move the side with the **smaller max** inward, update its max, add `max - height`.

**Pitfalls & edge cases:**
- **Update the max first, then add water** → water is never negative (no need for `max(0, …)`).
- Ends (`i = 0`, `i = n-1`) never hold water.
- `[]` or < 3 bars → 0.
- Easier way: build `leftMax[]` and `rightMax[]` arrays → same TC, O(n) SC.

**TC:** O(n) | **SC:** O(1) two pointers — O(n) with arrays

---

## 6. Longest Palindromic Substring (5)
**Method:** Expand around center. For each `i`, expand from `(i, i)` for **odd** length and `(i, i+1)` for **even** length while `s[l] == s[r]`. Track the longest.

**Pitfalls & edge cases:**
- **Forgetting the even case** → `"abba"` returns `"a"` instead of `"abba"`.
- Expand condition: `while l >= 0 and r < len(s) and s[l] == s[r]` (bounds before index).
- Length = `r - l + 1`, slice `s[l:r+1]`.
- One char → that char.

**TC:** O(n²) | **SC:** O(1)

---

## Common pitfalls across Two Pointers
1. `while l < r` vs `l <= r` — pairs need `<` (can't reuse the same element).
2. Inner skip loops must also check `l < r`, or the index goes out of range.
3. Opposite-end pointers usually need a **sorted** array — sort first if allowed.
4. Skip duplicates only where you add to the result.
