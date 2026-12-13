#!/usr/bin/env python3
"""
Standalone Zero-Dependency Exhaustive Verifier for
NIST PQC Additional Digital Signatures Round 2 Small-Prime-Field Boolean Circuits
(CROSS, LESS, SDitH, PERK: F_127, F_251, F_509, F_1021).

Verifies for all 44 circuits in circuits/index.json:
  1. SHA-256 integrity of every .slp file against circuits/index.json.
  2. Exact structural counts (inputs, outputs, total_gates, AND, XOR, XNOR,
     0 NOT gates, 0 dead gates, exact GD and AD).
  3. 100% EXHAUSTIVE functional correctness over the entire valid input domain
     (all 16,129 pairs for F_127, 63,001 for F_251, 259,081 for F_509,
      1,042,441 for F_1021, plus all unary/subgroup domains).
  4. Mandatory last-gate mutation control confirming fault detection on every circuit.
"""
import hashlib
import json
import pathlib
import sys
import time


def parse_slp(path: pathlib.Path):
    inputs = None
    outputs = None
    gates = []
    for raw in path.read_text().splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        if line.startswith("Inputs:"):
            inputs = line.split(":", 1)[1].strip().split()
            continue
        if line.startswith("Outputs:"):
            outputs = line.split(":", 1)[1].strip().split()
            continue
        parts = line.split()
        if len(parts) != 4:
            raise ValueError(f"{path.name}: malformed gate line: {line}")
        op, dst, a, b = parts
        if op not in ("AND", "XOR", "XNOR"):
            raise ValueError(f"{path.name}: forbidden gate op '{op}' (basis must be {{AND, XOR, XNOR}})")
        gates.append((op, dst, a, b))
    assert inputs is not None and outputs is not None, f"{path.name}: missing Inputs/Outputs"
    return inputs, outputs, gates


def analyze_slp(inputs, outputs, gates):
    defined = set(inputs)
    gd = {w: 0 for w in inputs}
    ad = {w: 0 for w in inputs}
    counts = {"AND": 0, "XOR": 0, "XNOR": 0}
    gate_by_dst = {}

    for op, dst, a, b in gates:
        assert a in defined and b in defined, f"Undefined wire used in {op} {dst} {a} {b}"
        assert dst not in defined, f"Duplicate wire definition: {dst}"
        defined.add(dst)
        gate_by_dst[dst] = (op, a, b)
        counts[op] += 1
        gd[dst] = max(gd[a], gd[b]) + 1
        ad[dst] = max(ad[a], ad[b]) + (1 if op == "AND" else 0)

    for o in outputs:
        assert o in defined, f"Undefined output {o}"

    # Dead-gate check via reverse reachability
    live = set(outputs)
    for op, dst, a, b in reversed(gates):
        if dst in live:
            live.add(a)
            live.add(b)
    dead = sum(1 for _, dst, _, _ in gates if dst not in live)

    return {
        "inputs": len(inputs),
        "outputs": len(outputs),
        "total_gates": len(gates),
        "and": counts["AND"],
        "xor": counts["XOR"],
        "xnor": counts["XNOR"],
        "not": 0,
        "gate_depth": max(gd[o] for o in outputs),
        "and_depth": max(ad[o] for o in outputs),
        "dead_gates": dead,
    }


def eval_bitsliced(inputs, outputs, gates, in_vecs, n_vecs):
    mask = (1 << n_vecs) - 1
    env = {inputs[i]: in_vecs[i] for i in range(len(inputs))}
    for op, dst, a, b in gates:
        va, vb = env[a], env[b]
        if op == "AND":
            env[dst] = va & vb
        elif op == "XOR":
            env[dst] = va ^ vb
        elif op == "XNOR":
            env[dst] = (va ^ vb) ^ mask
        else:
            raise ValueError(f"Unsupported op {op}")
    return [env[o] for o in outputs]


def check_unary(inputs, outputs, gates, domain, fn):
    n_in, n_out, n_vecs = len(inputs), len(outputs), len(domain)
    in_vecs = [0] * n_in
    exp_vecs = [0] * n_out
    for idx, x in enumerate(domain):
        bit = 1 << idx
        for b in range(n_in):
            if (x >> b) & 1:
                in_vecs[b] |= bit
        y = fn(x)
        for b in range(n_out):
            if (y >> b) & 1:
                exp_vecs[b] |= bit
    got = eval_bitsliced(inputs, outputs, gates, in_vecs, n_vecs)
    return got == exp_vecs


def check_binary(inputs, outputs, gates, k_a, k_b, p_a, p_b, fn):
    n_out = len(outputs)
    b_unit = [0] * k_b
    for j in range(p_b):
        bit = 1 << j
        for bi in range(k_b):
            if (j >> bi) & 1:
                b_unit[bi] |= bit
    ones_pb = (1 << p_b) - 1
    chunk_a = max(1, 4096 // p_b)
    for a0 in range(0, p_a, chunk_a):
        a1 = min(p_a, a0 + chunk_a)
        n_vecs = (a1 - a0) * p_b
        in_vecs = [0] * (k_a + k_b)
        exp_vecs = [0] * n_out
        for idx_a, a in enumerate(range(a0, a1)):
            shift = idx_a * p_b
            for bi in range(k_a):
                if (a >> bi) & 1:
                    in_vecs[bi] |= (ones_pb << shift)
            for bi in range(k_b):
                in_vecs[k_a + bi] |= (b_unit[bi] << shift)
            for j in range(p_b):
                y = fn(a, j)
                bit = 1 << (shift + j)
                for ob in range(n_out):
                    if (y >> ob) & 1:
                        exp_vecs[ob] |= bit
        got = eval_bitsliced(inputs, outputs, gates, in_vecs, n_vecs)
        if got != exp_vecs:
            return False
    return True


def make_spec(entry):
    field = entry["field"]
    prim = entry["primitive"]
    p_map = {"F_127": (127, 7), "F_251": (251, 8), "F_509": (509, 9), "F_1021": (1021, 10)}
    p, k = p_map[field]
    if prim == "add":
        return ("bin", k, k, p, p, lambda a, b, p=p: (a + b) % p)
    if prim == "sub":
        return ("bin", k, k, p, p, lambda a, b, p=p: (a - b) % p)
    if prim == "mul":
        return ("bin", k, k, p, p, lambda a, b, p=p: (a * b) % p)
    if prim == "sqr":
        return ("un", list(range(p)), lambda a, p=p: (a * a) % p)
    if prim == "inv":
        return ("un", list(range(p)), lambda a, p=p: 0 if a == 0 else pow(a, -1, p))
    if prim == "exp_g" and p == 127:
        return ("un", list(range(7)), lambda e: pow(2, e, 127))
    if prim == "mul_exp_g" and p == 127:
        return ("bin", 7, 3, 127, 7, lambda x, e: (x * pow(2, e, 127)) % 127)
    if prim == "exp_g" and p == 509:
        return ("un", list(range(127)), lambda e: pow(16, e, 509))
    raise ValueError(f"Unknown circuit spec: {entry['name']}")


def run_check(inputs, outputs, gates, spec):
    if spec[0] == "un":
        _, dom, fn = spec
        return check_unary(inputs, outputs, gates, dom, fn)
    _, ka, kb, pa, pb, fn = spec
    return check_binary(inputs, outputs, gates, ka, kb, pa, pb, fn)


def mutate_last_gate(gates):
    mut = list(gates)
    op, dst, a, b = mut[-1]
    new_op = "XNOR" if op == "XOR" else "XOR"
    mut[-1] = (new_op, dst, a, b)
    return mut


def main():
    t0 = time.time()
    root = pathlib.Path(__file__).resolve().parent
    index = json.loads((root / "circuits" / "index.json").read_text())
    assert len(index) == 44, f"Expected 44 circuits, found {len(index)}"

    # Verify restricted subgroup orders
    assert pow(2, 7, 127) == 1 and 2 != 1
    assert pow(16, 127, 509) == 1 and 16 != 1

    for entry in index:
        fpath = root / entry["file"]
        assert fpath.is_file(), f"Missing circuit file: {entry['file']}"
        sha = hashlib.sha256(fpath.read_bytes()).hexdigest()
        assert sha == entry["sha256"], f"SHA-256 mismatch on {entry['file']}"

        inputs, outputs, gates = parse_slp(fpath)
        stats = analyze_slp(inputs, outputs, gates)
        assert stats["not"] == 0, f"{entry['name']}: non-zero NOT count"
        assert stats["dead_gates"] == 0, f"{entry['name']}: dead gates detected"
        for key in ("inputs", "outputs", "total_gates", "and", "xor", "xnor", "not", "gate_depth", "and_depth", "dead_gates"):
            assert stats[key] == entry[key], f"{entry['name']}: stat mismatch on {key}: {stats[key]} != {entry[key]}"

        spec = make_spec(entry)
        assert run_check(inputs, outputs, gates, spec), f"Functional verification FAILED on {entry['name']}"

        # Mandatory mutation control: last-gate perturbation MUST fail
        mut_gates = mutate_last_gate(gates)
        assert not run_check(inputs, outputs, mut_gates, spec), f"Mutation control FAILED to catch error on {entry['name']}"

    print(f"[PASS] All {len(index)} circuits verified (SHA-256, 0 NOT, 0 dead gates, "
          f"100% exhaustive domain proofs, & 44/44 last-gate mutation controls) in {time.time() - t0:.2f}s.")


if __name__ == "__main__":
    main()
