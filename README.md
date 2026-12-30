# blood_markov

Markov-chain text generation for Blood. Builds an N-gram transition table from a corpus,
generates deterministic text from a seed, and serializes chains to a plain-text format so they
can ship as data files.

Tested against the 0.0.27 toolchain. Pre-alpha, unaudited.

## Install

```sh
blood pkg add github:SamiAhmed7777/blood_markov@v0.1.0
```

```blood
let c = blood_markov.build("the cat sat on the mat the cat sat", 1)
let text = blood_markov.generate(c, 20, 42u64)
let saved = blood_markov.serialize(c)
let loaded = blood_markov.deserialize(saved)?
```

## API

```blood
pub fn build(corpus: str, order: u64) -> Chain
pub fn generate(c: Chain, max_len: u64, seed: u64) -> str
pub fn serialize(c: Chain) -> str
pub fn deserialize(s: str) -> Chain fails { Error }
pub fn top_states(c: Chain, n: u64) -> Vec<str>

pub fn transition_weight(c: Chain, state: str, token: str) -> u64
pub fn state_weight(c: Chain, state: str) -> u64
pub fn order(c: Chain) -> u64
pub fn state_count(c: Chain) -> u64
pub fn Chain.new(order: u64) -> Chain

pub enum Error { BadHeader, BadOrder, BadLine { at: u64 }, BadWeight { at: u64 } }
```

### Behaviour

- **Tokens** are whitespace-separated runs of `corpus` (`std.text.split_whitespace`).
- **State** is the last `order` tokens joined by one space; a transition points at the next
  token with a weight (count). `order` is clamped to at least 1. A corpus with `<= order` tokens
  produces an empty chain.
- **generate** picks a start state from the chain's insertion order using `std.rand.seeded(seed)`,
  emits its tokens (capped at `max_len`), then walks transitions, choosing by weighted draw from
  the same RNG. Output has at most `max_len` tokens and stops early at a dead end. Same chain +
  same seed => identical string. `max_len == 0` or an empty chain returns `""`.
- **top_states** returns up to `n` state keys by total outgoing weight, descending; ties keep
  insertion order.
- **serialize** writes:
  ```
  blood_markov 1
  order 2
  the cat<TAB>sat<TAB>2
  ```
  Tokens contain no whitespace, so tab-separated fields need no escaping. **deserialize**
  validates the header, order (`>= 1`), three tab-separated fields per line, non-empty state and
  token, state token count equal to `order`, and a positive integer weight. Insertion order is
  preserved, so generation after a round-trip is identical for every seed.
- **transition_weight** returns 0 for an unknown state or token; **state_weight** is the sum of
  outgoing weights (0 for an unknown state).

## Honest scope

- N-gram only: no stemming, no tokenization beyond whitespace splitting, no sentence
  boundaries, no part-of-speech, no neural or statistical language model, no backoff or
  smoothing. Unseen states have no transitions, so generation can stop early.
- Case and punctuation are preserved as separate tokens; there is no normalization or
  lowercasing.
- `generate` starts from a random existing state (not a user-supplied start phrase) and only
  samples; there is no beam search, temperature, or minimum-length guarantee.
- Serialization is a simple tab-separated text format with no escaping; it assumes tokens never
  contain tabs or newlines (guaranteed when built from `build`, not for hand-written files).
- Single-threaded, in-memory; no persistence beyond `serialize`/`deserialize`.
