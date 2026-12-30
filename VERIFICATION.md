# Verification evidence for blood_markov

Toolchain: blood 0.0.27 (#b574eb11, store vintage #b6a0044a)

## blood check
ok: check

## blood lint
ok: 0 lint findings

## blood test --release (fresh execution, cache bypassed)
ok listed=0 picked=9 executed=9 passed=9 failed=0 skipped=0 refused=0

## blood test --list
query-v2 test scope=workspace
blood_markov.build handles short and empty corpora (depth 0, Direct)
blood_markov.deserialize rejects malformed text (depth 0, Direct)
blood_markov.generate is deterministic for a seed (depth 0, Direct)
blood_markov.order 1 chain reproduces corpus bigrams (depth 0, Direct)
blood_markov.order 1 generation only follows known bigrams (depth 0, Direct)
blood_markov.order 2 chain uses token pairs as states (depth 0, Direct)
blood_markov.serialization round-trip for order 1 and empty chains (depth 0, Direct)
blood_markov.serialization round-trip preserves generation (depth 0, Direct)
blood_markov.top_states ranks by outgoing weight (depth 0, Direct)
ok listed=9 picked=9 executed=0 passed=0 failed=0 skipped=0 refused=0

## Independent vector generator (python3 scripts/gen_vectors.py)
order1_states=5 order2_states=4 top3=['the', 'cat', 'sat'] serialize_bytes=173 all_match=True
