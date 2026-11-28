import re, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

# --- minimal VCD parser (top-level tb signals only) ---
ids, vals, scope = {}, {}, []
want = ["clk","reset_n","l","r","la","lb","lc","ra","rb","rc"]
t = 0
for line in open("sim/ford_tail.vcd"):
    line = line.strip()
    if line.startswith("$scope"): scope.append(line.split()[2])
    elif line.startswith("$upscope"): scope.pop()
    elif line.startswith("$var") and len(scope)==1:
        p = line.split(); name = p[4]
        if name in want and p[3] not in ids: ids[p[3]] = name; vals[name] = []
    elif line.startswith("#"): t = int(line[1:])/1000.0   # ps -> ns
    elif line and line[0] in "01xz" and line[1:] in ids:
        vals[ids[line[1:]]].append((t, int(line[0])))
T_END = 198.0
plt.rcParams.update({"font.family":"DejaVu Sans","font.size":9})
fig, axs = plt.subplots(len(want), 1, figsize=(11, 5.6), sharex=True)
colors = {"clk":"#444","reset_n":"#b00020","l":"#0b5fa5","r":"#0b5fa5"}
for ax, n in zip(axs, want):
    pts = vals[n]; xs, ys = [], []
    for i,(tt,v) in enumerate(pts):
        if xs: xs.append(tt); ys.append(ys[-1])
        xs.append(tt); ys.append(v)
    xs.append(T_END); ys.append(ys[-1])
    c = colors.get(n, "#d9480f" if n[0]=="l" else "#2b8a3e")
    ax.plot(xs, ys, color=c, lw=1.6, drawstyle="default")
    ax.fill_between(xs, 0, ys, step=None, color=c, alpha=0.10)
    ax.set_ylim(-0.25, 1.35); ax.set_yticks([])
    ax.set_ylabel(n, rotation=0, ha="right", va="center", fontweight="bold")
    for s in ("top","right","left"): ax.spines[s].set_visible(False)
    ax.grid(axis="x", color="#ddd", lw=0.5)
# state annotations
ann = [(25,"B"),(35,"C"),(45,"D"),(55,"A"),(65,"E"),(75,"F"),(85,"G"),(95,"A"),(105,"B"),(115,"C"),(125,"D"),(135,"A"),(145,"E"),(155,"F")]
for x,s in ann:
    axs[0].text(x+5, 1.55, s, ha="center", fontsize=8, color="#333", clip_on=False)
axs[0].text(0, 1.55, "state:", fontsize=8, color="#333", ha="left", clip_on=False)
axs[-1].set_xlabel("time (ns)"); axs[-1].set_xlim(0, T_END)
fig.suptitle("Simulation waveform – ford_tail (100 MHz clock, active-low async reset)", fontweight="bold", y=0.995)
fig.tight_layout(); fig.savefig("figs/waveform.pdf"); fig.savefig("figs/waveform.png", dpi=200)
print({k:len(v) for k,v in vals.items()})
