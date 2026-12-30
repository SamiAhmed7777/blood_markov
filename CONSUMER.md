# Consumer verification for blood_markov

Throwaway consumer at /tmp/consumer-blood_markov/consumer, created with `blood new consumer --lib`,
then `blood pkg add github:SamiAhmed7777/blood_markov@v0.1.0`.

## package.blood after add
```blood
Package {
    name: "consumer"
    version: "0.1.0"
    deps: [Dep { name: "blood_markov", source: .Git { url: "https://github.com/SamiAhmed7777/blood_markov.git", tag: "v0.1.0" } }]
}
```

## consumer test source (lib.blood)
```blood
namespace consumer

test "consumer calls blood_markov through its namespace" {
    let c = blood_markov.build("the cat sat on the mat the cat sat", 1)
    assert blood_markov.order(c) == 1
    assert blood_markov.state_count(c) == 5
    assert blood_markov.transition_weight(c, "the", "cat") == 2
    let g1 = blood_markov.generate(c, 12, 42u64)
    let g2 = blood_markov.generate(c, 12, 42u64)
    assert g1 == g2
    assert g1.len() > 0
    let text = blood_markov.serialize(c)
    let back = blood_markov.deserialize(text)?
    assert blood_markov.generate(back, 12, 42u64) == g1
    let top = blood_markov.top_states(c, 2)
    assert top[0] == "the"
    assert top[1] == "cat"
}
```

## blood test output
```text
ok listed=0 picked=1 executed=0 passed=1 failed=0 skipped=0 refused=0 cached=1
```
