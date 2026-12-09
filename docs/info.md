<!---

This file is used to generate your project datasheet. Please fill in the information below and delete any unused
sections.

You can also include images in this folder and reference them in the markdown. Each image must be less than
512 kb in size, and the combined size of all images must be less than 1 MB.
-->

## How it works

This project implements a positive-edge-triggered D flip-flop inside the `tt_um_SpoonTooBig_DFF` top module[cite: 4, 5]. When `rst_n` is pulled low (`0`), `q` resets to `0` (`qnot` to `1`). When `rst_n` is high (`1`) and `ena` is high (`1`), the flip-flop captures `d` (`ui[0]`) on each rising edge of `clk` and drives `q` on `uo[0]` and its complement `qnot` on `uo[1]`[cite: 4, 5]. Unused output bits (`uo[7:2]`), bidirectional outputs (`uio_out`), and bidirectional output enables (`uio_oe`) are tied low (`0`)[cite: 4].

## How to test

1. Assert `rst_n = 0` with `ena = 1` and verify `q` (`uo_out[0]`) starts at `0`[cite: 4, 8].
2. Set `rst_n = 1` and apply input values on `ui_in[0]` (`d`)[cite: 4, 5, 8].
3. Step `clk` across rising edges and verify `uo_out[0]` updates to `d` (and holds between clock edges), while `uo_out[1]` reflects `~q`[cite: 4, 8].
4. Run the `cocotb` testbench in `test/` (`make`) to verify reset, capture, and hold behavior automatically[cite: 6, 8].

## External hardware

None required.