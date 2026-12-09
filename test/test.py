# SPDX-FileCopyrightText: © 2024 Tiny Tapeout
# SPDX-License-Identifier: Apache-2.0

import cocotb
from cocotb.clock import Clock
from cocotb.triggers import ClockCycles, RisingEdge


@cocotb.test()
async def test_project(dut):
    dut._log.info("Start")

    clock = Clock(dut.clk, 10, units="us")
    cocotb.start_soon(clock.start())

    dut._log.info("Reset")
    dut.ena.value = 1
    dut.ui_in.value = 0
    dut.uio_in.value = 0
    dut.rst_n.value = 0
    await ClockCycles(dut.clk, 5)
    assert int(dut.uo_out.value) & 1 == 0

    dut.rst_n.value = 1
    await ClockCycles(dut.clk, 1)

    dut._log.info("Test D=1 capture")
    dut.ui_in[0].value = 1
    await RisingEdge(dut.clk)
    await ClockCycles(dut.clk, 1)
    assert int(dut.uo_out.value) & 1 == 1

    dut._log.info("Test D=0 capture")
    dut.ui_in[0].value = 0
    await RisingEdge(dut.clk)
    await ClockCycles(dut.clk, 1)
    assert int(dut.uo_out.value) & 1 == 0

    dut._log.info("Test hold between clock edges")
    dut.ui_in[0].value = 1
    await ClockCycles(dut.clk, 1)
    assert int(dut.uo_out.value) & 1 == 0

    await RisingEdge(dut.clk)
    await ClockCycles(dut.clk, 1)
    assert int(dut.uo_out.value) & 1 == 1