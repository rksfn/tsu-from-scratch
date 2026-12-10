# Gaps

Holes found in my understanding. Open ones block the steps that depend on them.

## Open

- **What makes a TSU new** (2026-12-08). Belief: the novelty is using thermal noise, which normal chips only avoid. Missing: normal chips already harvest thermal noise (hardware RNGs). Unresolved: what a TSU does with noise that an RNG doesn't.

- **Joint table vs conditional rules** (2026-12-09). Answered 2^4 and 2^1000 for the last bit's cases. The correct counts are 2^3 and 2^999. He mixed up the rows of the full joint table (2^n) with the cases for the last bit (2^(n-1)). He got this right in an earlier ChatGPT session, so it hasn't held yet.
- **Independent vs fair** (2026-12-09). Said "p = 0 means a fair coin". Independent bits can each have any bias. He answered the 0.2 / 0.6 / 0.9 example correctly once. Needs his written resolution and a re-test.
- **Joint vs conditional probability** (2026-12-09, in ChatGPT). Used 0.3 as P(b=1 | a=0). Fixed in that session by restricting and renormalizing (0.3 / 0.4). Fixed once, never re-tested. Re-tested on 2026-12-10 and failed: see the three entries dated 2026-12-10 below.
- **Threshold vs probability** (2026-12-09, in ChatGPT). Wrote `r > 0.6` for a 60% event. Probability is the length of the chosen interval. Fixed once, never re-tested. 2026-12-10: `sample_independent.py` uses `r2 > 2 / 3` correctly for 1/3. That's evidence, but the gap stays open until his resolution and a re-test.
- **Counting binary configurations** (2026-12-08). Said 1000^1000 for 1,000 bits. Each bit has 2 values, so each extra bit doubles the count. Linked to the joint-vs-conditional off-by-one above.
- **Relevant inputs vs all inputs** (2026-12-09, in ChatGPT). Counted 4 rules when c depends only on b. Inputs that don't matter need no separate rules. Fixed once, never re-tested.
- **Conditioning vs dependence** (2026-12-09, in log). He wrote that conditional probability is "when there's dependency". P(b | a) is the probability of b once a is known, and it exists even when b doesn't depend on a (then P(b | a) = P(b)). Dependence is a separate property.
- **Formula notation** (2026-12-09, in log). He wrote "2p(1 + (n − p)) − 1" for the derived 2^p(n − p + 1) − 1. 2p and 2^p are different numbers. This could be a typo or a slip. 2026-12-10: his notebook has 2^p(1 + (n − p)) − 1 handwritten correctly, so this looks like a typing slip. It still needs his note.
- **Conditional from counts** (2026-12-10, session 2). Gave P(b=1 | a=1) = 20%. It is 20k / 60k = 1/3. He used 1/3 correctly when he predicted the sample.py counts, so he can do the computation in code but can't yet link it to the P( | ) notation.
- **Joint computed as joint × marginal** (2026-12-10, session 2). Gave P(a=1, b=1) = 0.6 × 0.2 = 12%. But 0.2 (20k / 100k) is already the joint. He plugged the joint into the slot for P(b=1 | a=1) in P(a)·P(b | a). The correct answer is 20%. He didn't know the comma notation cold and looked it up in another AI mid-question.
- **Direction of conditioning** (2026-12-10, session 2). Gave P(a=1 | b=1) = 50% × 20% = 10%. The correct answer is 20k / 50k = 40%. He sensed it was "backward" but didn't restrict to the b=1 runs. Then on a new case (same session) he gave P(a=0 | b=0) = 30k/40k. That's the a=0 group again and the wrong cell; the correct answer is 10k/50k = 0.2. He defaults to conditioning on a, which is the order the code samples in. On the next retry he found 10k/50k but asked "why on earth would I divide 10k by 50k?". He also labelled 40k/50k as "P(b=0 | a)" when it is P(a=1 | b=0). He can follow the counting steps but doesn't yet see a conditional as a fraction of a smaller group.
- **Picking the joint cell** (2026-12-10, session 2, new case). Gave P(a=0, b=0) = 20k/100k. The a0b0 box is 10k, so the answer is 0.1. He got the joint P(a=1, b=1) right just before.
- **Joint as product of marginals** (2026-12-10, session 2, retry). Gave P(a=1, b=1) = 60k/100k × 50k/100k. That product only holds if a and b are independent, and in sample.py they aren't (it gives 30%; the true answer is 20%). For P(b=1 | a=1) he wrote 60k/100k / 3. He couldn't do P(a=1 | b=1) and said "I don't know".
- **Marginal vs joint** (2026-12-10, session 2). Wrote "P(b=1) is 20%". P(b=1) = 50k / 100k = 50%. The 20% is P(a=1, b=1).
- **Reading the spec** (2026-12-10, session 2). The task asked for P(b=1) = 30% with b independent of a. He built 1/3 instead (`r2 > 2 / 3` in `.scratch/sample_independent.py`). The independence and the threshold logic are both correct; only the target number drifted. Likely a slip.
- **Numerator from outside the group** (2026-12-10, session 3). Counts: a0b0=30, a0b1=10, a1b0=15, a1b1=45. He counted the a=1 group correctly (60) but gave 10/60 for the share of b=1 inside it. 10 is the a=0, b=1 box, which lies outside the a=1 group. The correct answer is 45/60. His explanation: he grabbed the number without checking which box it came from. He called b=1 a "row" when it is a column.
- **Count vs probability** (2026-12-10, session 3). For P(a=0, b=0) he answered "30" and for P(b=1) he answered "55". Those are counts. The probabilities are 30/100 and 55/100. When the group is all runs, he drops the denominator. He also skipped the requested "group, box, fraction" format on all three.
- **Variable mix-up** (2026-12-10, session 3). Wrote "a has 1/3 chance to be 1, lines 16:18". Those lines set b, not a. Likely a slip, but the prediction around it was correct (1/3).
- **Running totals vs contributions** (2026-12-09, in ChatGPT, math). Summed cumulative totals, which counted earlier terms again. Fixed once, never re-tested.

## Closed
