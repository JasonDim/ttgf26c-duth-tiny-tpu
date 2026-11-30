
# SPDX-FileCopyrightText: © 2024 Tiny Tapeout
# SPDX-License-Identifier: Apache-2.0

import random

import cocotb
from cocotb.clock import Clock
from cocotb.triggers import ClockCycles, RisingEdge, FallingEdge, Timer


# Convert signed integer to 3-bit representation
def to_u3(value):
    return value & 0x7


# Convert 7-bit representation to signed integer
def from_s7(value):
    return value - 128 if value >= 64 else value


# Reference matrix multiplication in Python
def matmul(A, B):
    return [
        [
            sum(A[i][k] * B[k][j] for k in range(2))
            for j in range(2)
        ]
        for i in range(2)
    ]


async def reset(dut):

    dut.ena.value = 1
    dut.ui_in.value = 0
    dut.uio_in.value = 0
    dut.rst_n.value = 0

    Clock(dut.clk, 10, unit="us").start()

    await ClockCycles(dut.clk, 10)

    await FallingEdge(dut.clk)
    dut.rst_n.value = 1

    await ClockCycles(dut.clk, 2)
    await Timer(1, unit="us")


def drive_ab(dut, a, b):

    dut.uio_in.value = to_u3(a) | (to_u3(b) << 3)


async def run_matmul(dut, A, B, start_cycles=1):

    # Input schedule required by the controller
    data = {
        2: (A[0][0], B[0][0]),
        3: (A[1][0], B[0][1]),
        4: (A[0][1], B[1][0]),
        5: (A[1][1], B[1][1]),
    }

    # Start, clear, send data and wait for completion
    for cycle in range(max(8, start_cycles + 1)):

        await FallingEdge(dut.clk)

        dut.ui_in.value = int(cycle < start_cycles)

        if cycle in data:
            drive_ab(dut, *data[cycle])
        else:
            drive_ab(dut, 0, 0)

        await RisingEdge(dut.clk)
        await Timer(1, unit="us")

        if cycle >= 6:
            assert (int(dut.uo_out.value) >> 7) == 1, (
                "Done should be high"
            )

    # Read the four accumulator values
    result = [[0, 0], [0, 0]]

    for sel in range(4):

        await FallingEdge(dut.clk)

        dut.ui_in.value = sel << 1

        await Timer(1, unit="us")

        raw = int(dut.uo_out.value)

        assert (raw >> 7) == 1, (
            "Done dropped while reading"
        )

        result[sel // 2][sel % 2] = from_s7(raw & 0x7F)

    await FallingEdge(dut.clk)
    dut.ui_in.value = 0

    return result


async def check(dut, A, B, start_cycles=1):

    expected = matmul(A, B)

    result = await run_matmul(
        dut, A, B, start_cycles=start_cycles
    )

    assert result == expected, (
        f"A = {A}, B = {B}, "
        f"Expected = {expected}, Got = {result}"
    )

    dut._log.info(f"PASS: {result}")


# TEST 1: Basic matrix multiplication

@cocotb.test()
async def test_example(dut):

    await reset(dut)

    A = [[1, 2], [3, -1]]
    B = [[2, 0], [1, -2]]

    await check(dut, A, B)


# TEST 2: Reset

@cocotb.test()
async def test_reset_state(dut):

    await reset(dut)

    assert (int(dut.uo_out.value) >> 7) == 0

    for sel in range(4):

        await FallingEdge(dut.clk)

        dut.ui_in.value = sel << 1

        await Timer(1, unit="us")

        assert int(dut.uo_out.value) == 0


# TEST 3: Identity and zero matrices

@cocotb.test()
async def test_identity_and_zero(dut):

    await reset(dut)

    I = [[1, 0], [0, 1]]
    Z = [[0, 0], [0, 0]]
    M = [[3, -4], [-2, 1]]

    await check(dut, M, I)
    await check(dut, I, M)
    await check(dut, M, Z)
    await check(dut, Z, M)


# TEST 4: Extreme signed values

@cocotb.test()
async def test_extremes(dut):

    await reset(dut)

    A = [[-4, -4], [-4, -4]]
    B = [[-4, -4], [-4, -4]]

    await check(dut, A, B)

    A = [[3, 3], [3, 3]]
    B = [[3, 3], [3, 3]]

    await check(dut, A, B)

    A = [[-4, -4], [-4, -4]]
    B = [[3, 3], [3, 3]]

    await check(dut, A, B)

    A = [[-4, 3], [3, -4]]
    B = [[3, -4], [-4, 3]]

    await check(dut, A, B)


# TEST 5: Multiple operations without reset

@cocotb.test()
async def test_back_to_back(dut):

    await reset(dut)

    rng = random.Random(1234)

    for _ in range(20):

        A = [
            [rng.randint(-4, 3) for _ in range(2)]
            for _ in range(2)
        ]

        B = [
            [rng.randint(-4, 3) for _ in range(2)]
            for _ in range(2)
        ]

        await check(dut, A, B)


# TEST 6: Start held high for multiple cycles

@cocotb.test()
async def test_start_held_high(dut):

    await reset(dut)

    A = [[2, -3], [1, 3]]
    B = [[-1, 2], [3, -4]]

    await check(dut, A, B, start_cycles=3)
    await check(dut, B, A, start_cycles=6)
    await check(dut, A, B, start_cycles=10)

    # Check that normal operation still works
    await check(dut, A, B)
