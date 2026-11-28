# Ford-Style Sequential Tail Light (Verilog FSM)

Bonus task, Digital Electronics Lab, UIU.
Sequential turn signal of late-1960s Fords (Thunderbird / Mustang) as a 7-state Moore FSM.

![waveform](figs/waveform.png)

## Behavior
| Left | Right |
|------|-------|
| A → B `100000` → C `110000` → D `111000` → A | A → E `000100` → F `000110` → G `000111` → A |

- Output `{la,lb,lc,ra,rb,rc}` = state code, no output decoder
- Left has priority if both requested
- Async active-low `reset_n`
- Latch-free RTL

## Files
```
rtl/ford_tail.v       RTL
tb/ford_tail_tb.v     self-checking testbench
sim/log.txt           simulation log (12/12 pass)
figs/                 waveform + plot script
report.pdf            full report
report.tex            LaTeX source
```

## Run
```bash
iverilog -o sim/a.out rtl/ford_tail.v tb/ford_tail_tb.v
vvp sim/a.out
python3 figs/plot_wave.py
```
Designed and simulated in Cadence; re-verified with Icarus Verilog.

## Authors
Sabbir Ahmed, Hasan Rayhan Rabbe: EEE, United International University
