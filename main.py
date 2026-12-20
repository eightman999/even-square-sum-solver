import os, glob
I = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
O = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(O, exist_ok=True)
for f in glob.glob(I + "/*.in"):
    s = 0
    for t in open(f, "rb").read().split():
        if not t[-1] & 1:
            x = int(t)
            s += x * x
    open(O + "/" + os.path.basename(f)[:-3] + ".out", "w").write(str(s) + "\n")
