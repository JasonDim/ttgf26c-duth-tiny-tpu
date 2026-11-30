# SPDX-FileCopyrightText: © 2024 Tiny Tapeout
# SPDX-License-Identifier: Apache-2.0

import cocotb
from cocotb.clock import Clock
from cocotb.triggers import ClockCycles


@cocotb.test()
async def test_project(dut):
    dut._log.info("Start")
# SPDX-FileCopyrightText: © 2024 Tiny Tapeout
# SPDX-License-Identifier: Apache-2.0

import random

import cocotb
from cocotb.clock import Clock
from cocotb.triggers import ClockCycles, FallingEdge, Timer

# ----------------------------------------------------------------------------
# Pinout:
#   ui_in[0]     start
#   ui_in[2:1]   read_sel (0=C00, 1=C01, 2=C10, 3=C11)
#   uio_in[2:0]  a (signed 3-bit)
#   uio_in[5:3]  b (signed 3-bit)
#   uo_out[6:0]  c (signed 7-bit)
#   uo_out[7]    done
# ----------------------------------------------------------------------------


def to_u3(v):
    """signed int (-4..3) -> 3-bit two's complement"""
    return v & 0b111


def from_s7(v):
    """7-bit two's complement -> signed int"""
    return v - 128 if v >= 64 else v


def matmul(A, B):
    return [
        [sum(A[i][k] * B[k][j] for k in range(2)) for j in range(2)]
        for i in range(2)
    ]


async def reset(dut):
    clock = Clock(dut.clk, 10, unit="us")
    cocotb.start_soon(clock.start())
    dut.ena.value = 1
    dut.ui_in.value = 0
    dut.uio_in.value = 0
    dut.rst_n.value = 0
    await ClockCycles(dut.clk, 10)
    dut.rst_n.value = 1
    await ClockCycles(dut.clk, 2)


def drive_ab(dut, a, b):
    dut.uio_in.value = to_u3(a) | (to_u3(b) << 3)


async def run_matmul(dut, A, B, start_cycles=1):
    """
    Run one multiplication using the protocol:
      cycle 0: start=1
      cycle 1: clear (a/b ignored)
      cycle 2: A00,B00   cycle 3: A10,B01
      cycle 4: A01,B10   cycle 5: A11,B11
      cycle 6: wait      cycle 7: done=1
    Returns the 2x2 result matrix read via read_sel.
    start_cycles > 1 keeps start high for that many cycles (starting at
    cycle 0) while the schedule stays the same: this checks that holding
    start high does not restart the computation (edge detection).
    """
    data = {
        2: (A[0][0], B[0][0]),
        3: (A[1][0], B[0][1]),
        4: (A[0][1], B[1][0]),
        5: (A[1][1], B[1][1]),
    }

    for cycle in range(8):
        await FallingEdge(dut.clk)
        dut.ui_in.value = 1 if cycle < start_cycles else 0
        if cycle in data:
            drive_ab(dut, *data[cycle])

    # we are now in cycle 7: done should be high
    assert (int(dut.uo_out.value) >> 7) & 1 == 1, "done did not go high"

    # read the 4 results
    result = [[0, 0], [0, 0]]
    for sel in range(4):
        dut.ui_in.value = sel << 1
        await Timer(1, unit="us")
        raw = int(dut.uo_out.value)
        assert (raw >> 7) & 1 == 1, "done dropped while reading"
        result[sel >> 1][sel & 1] = from_s7(raw & 0x7F)
    dut.ui_in.value = 0
    return result


async def check(dut, A, B, **kw):
    got = await run_matmul(dut, A, B, **kw)
    exp = matmul(A, B)
    assert got == exp, f"A={A} B={B}: got {got}, expected {exp}"


@cocotb.test()
async def test_example(dut):
    """Example from the datasheet."""
    dut._log.info("Start")
    await reset(dut)

    A = [[1, 2], [3, -1]]
    B = [[2, 0], [1, -2]]
    await check(dut, A, B)  # C = [[4, -4], [5, 2]]
    dut._log.info("Example OK")


@cocotb.test()
async def test_reset_state(dut):
    """After reset, done must be low."""
    await reset(dut)
    assert (int(dut.uo_out.value) >> 7) & 1 == 0, "done should be 0 after reset"


@cocotb.test()
async def test_identity_and_zero(dut):
    """Identity matrix and zero matrix."""
    await reset(dut)
    I = [[1, 0], [0, 1]]
    Z = [[0, 0], [0, 0]]
    M = [[3, -4], [-2, 1]]
    await check(dut, M, I)
    await check(dut, I, M)
    await check(dut, M, Z)


@cocotb.test()
async def test_extremes(dut):
    """Extreme values: the largest magnitude (32) must fit in 7 bits."""
    await reset(dut)
    await check(dut, [[-4, -4], [-4, -4]], [[-4, -4], [-4, -4]])  # all 32
    await check(dut, [[3, 3], [3, 3]], [[3, 3], [3, 3]])          # all 18
    await check(dut, [[-4, 3], [3, -4]], [[3, -4], [-4, 3]])      # mixed signs


@cocotb.test()
async def test_back_to_back(dut):
    """Several multiplications in a row, without reset (clear must work)."""
    await reset(dut)
    random.seed(1234)
    for _ in range(20):
        A = [[random.randint(-4, 3) for _ in range(2)] for _ in range(2)]
        B = [[random.randint(-4, 3) for _ in range(2)] for _ in range(2)]
        await check(dut, A, B)


@cocotb.test()
async def test_start_held_high(dut):
    """Holding start high must not restart the computation (edge detect)."""
    await reset(dut)
    A = [[2, -3], [1, 3]]
    B = [[-1, 2], [3, -4]]
    await check(dut, A, B, start_cycles=3)
    await check(dut, B, A, start_cycles=6)  # held high during all data cycles
    # and a normal run still works afterwards
    await check(dut, A, B)
    # Set the clock period to 10 us (100 KHz)
    clock = Clock(dut.clk, 10, unit="us")
    cocotb.start_soon(clock.start())

    # Reset
    dut._log.info("Reset")
    dut.ena.value = 1
    dut.ui_in.value = 0
    dut.uio_in.value = 0
    dut.rst_n.value = 0
    await ClockCycles(dut.clk, 10)
    dut.rst_n.value = 1

    dut._log.info("Test project behavior")

    # Set the input values you want to test
    dut.ui_in.value = 20
    dut.uio_in.value = 30

    # Wait for one clock cycle to see the output values
    await ClockCycles(dut.clk, 1)

    # The following assersion is just an example of how to check the output values.
    # Change it to match the actual expected output of your module:
    assert dut.uo_out.value == 50

    # Keep testing the module by changing the input values, waiting for
    # one or more clock cycles, and asserting the expected output values.
