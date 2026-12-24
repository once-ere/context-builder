// Each scalar operation appends one exact signed integer. Negative operations
// compare registers and count components, with no change to the register list.
use std::collections::BTreeMap;
use std::{env, fs};
fn verify(path: &str) {
    let source = fs::read_to_string(path).expect("instruction file");
    let mut values = vec![0_i64];
    let mut counts = BTreeMap::new();
    for row in source.lines() {
        let fields: Vec<i64> = row.split_whitespace().map(|s| s.parse().unwrap()).collect();
        let [op, a, b]: [i64; 3] = fields.try_into().unwrap();
        if op == 0 {
            values.push(a);
            continue;
        }
        let (x, y) = (values[a as usize], values[b as usize]);
        match op {
            1 => values.push(x + y),
            2 => values.push(x * y),
            ..=-1 => {
                assert_eq!(x, y, "check {}", -op);
                *counts.entry(-op).or_insert(0) += 1;
            }
            _ => panic!("unknown operation"),
        }
    }
    assert!(!counts.is_empty());
    for (id, count) in counts {
        println!("{id} {count}");
    }
}
fn main() {
    verify(&env::args().nth(1).expect("instruction file path"));
}
