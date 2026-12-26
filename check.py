"""Regression checks for the AI-assisted starter simulator."""
from math import isclose
from rack import simulate

def run(work, policy):
    rows = list(simulate(work, 3000, policy))
    assert all(480 <= r[2] <= 3000.00001 for r in rows)
    assert rows[-1][-1] == 0
    assert all(a[-1] >= b[-1] for a, b in zip(rows, rows[1:]))
    return len(rows), sum(r[2] for r in rows) / 3600

if __name__ == "__main__":
    fixed = run([4,5,6,10,14,18,25,45], "static")
    adaptive = run([4,5,6,10,14,18,25,45], "adaptive")
    assert (fixed[0], adaptive[0]) == (59,47)
    assert isclose(100*(adaptive[1]/fixed[1]-1), 5.75140205367, abs_tol=1e-7)
    assert run([10]*8, "static") == run([10]*8, "adaptive")
    for label, (seconds, wh) in (("Fixed", fixed), ("Adaptive", adaptive)):
        print(f"{label}: {seconds} s, {wh:.2f} Wh")
    print("Baseline checks passed.")
