# Focused sign-off checks: 2x2 signed 3-bit matmul vs golden model (boundaries, random, repeated, reset).
import itertools, random, cocotb
from test import reset, run_matmul, matmul
def wrap7(x): return ((x + 64) % 128) - 64
async def chk(dut, A, B):
    exp = [[wrap7(v) for v in r] for r in matmul(A, B)]
    got = await run_matmul(dut, A, B)
    assert got == exp, f"A={A} B={B} got={got} exp={exp}"
    assert all(-24 <= v <= 32 for r in matmul(A, B) for v in r), "range: 7-bit result never overflows"

@cocotb.test()
async def test_boundaries(dut):
    await reset(dut)
    vals = [-4, -1, 0, 3]
    rng = random.Random(7)
    cases = [([[a, a], [a, a]], [[b, b], [b, b]]) for a in vals for b in vals]   # uniform extremes incl. (-4)*(-4)*2=32
    cases += [([[-4, 3], [3, -4]], [[-4, -4], [3, 3]]), ([[3, -4], [-4, 3]], [[3, -4], [-4, 3]])]
    for A, B in cases: await chk(dut, A, B)

@cocotb.test()
async def test_random_golden(dut):
    await reset(dut)
    rng = random.Random(2026)
    for n in range(300):
        A = [[rng.randint(-4, 3) for _ in range(2)] for _ in range(2)]
        B = [[rng.randint(-4, 3) for _ in range(2)] for _ in range(2)]
        await chk(dut, A, B)
        if n % 100 == 99: await reset(dut)          # repeated reset between batches
