#!/bin/bash
# From the project root, run outside the sandbox using the owner's local applications.
# Use one private temporary directory per run. No third-party packages are needed.
set -euo pipefail
cd "$(dirname "$0")/.."
source scripts/environment.sh
tmp=$(mktemp -d)
trap 'rm -rf -- "$tmp"' EXIT
export CARGO_TARGET_DIR="$tmp/target" RUSTC=/Users/nsh/.cargo/bin/rustc
cargo=/Users/nsh/.cargo/bin/cargo
manifest=checks/rust/Cargo.toml
python checks/program.py "$tmp/program"
"$cargo" build --offline --manifest-path "$manifest"
"$cargo" run --offline --manifest-path "$manifest" -- "$tmp/program" > "$tmp/rust"
cmake -S checks/c -B "$tmp/cmake"
cmake --build "$tmp/cmake"
"$tmp/cmake/verify" "$tmp/program" > "$tmp/c"
clang++ -std=c++17 -Wall -Wextra -ftrapv checks/cpp/main.cpp -o "$tmp/cxx"
"$tmp/cxx" "$tmp/program" > "$tmp/cpp"
ruby checks/ruby/main.rb "$tmp/program" > "$tmp/ruby"
python checks/python/main.py "$tmp/program" > "$tmp/python"
# When the local WolframScript link cannot start, the same installed
# kernel can evaluate the identical file directly. Never skip its tests.
kernel=/Applications/Wolfram.app/Contents/MacOS/WolframKernel
if [[ "${DIRECT_WOLFRAM_KERNEL:-0}" == 1 ]]; then
    wolfram=("$kernel" -script)
else
    wolfram=(/Applications/WolframScript.app/Contents/MacOS/wolframscript -local "$kernel" -file)
fi
"${wolfram[@]}" checks/mathematica/main.wls "$tmp/program" > "$tmp/mathematica" || {
    cat "$tmp/mathematica" >&2
    exit 4
}
for name in c cpp python ruby mathematica; do diff -u "$tmp/rust" "$tmp/$name"; done
# Retain each implementation's own output, including Cargo's standard output.
for name in rust c cpp python ruby mathematica; do
    echo "$name"
    cat "$tmp/$name"
done > "$tmp/run.txt"
cp "$tmp/run.txt" checks/evidence/run.txt
cat "$tmp/rust"
