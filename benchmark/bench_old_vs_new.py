"""Back-to-back benchmark of two compiled versions of the project on the SAME machine (never compare timings across machines).
   javac -d classes_old <old>/src/*.java ;  javac -d classes_new <new>/src/*.java
   python bench_old_vs_new.py classes_old classes_new <data_dir> [--quick] [--reps 3]
Prints total time, EAECS time, peak heap, and whether itemset hash + join count are identical (they must be)."""
import subprocess, json, statistics as st, sys, os
a = [x for x in sys.argv[1:] if not x.startswith("--")]; old, new, D = a[0], a[1], a[2]
quick = "--quick" in sys.argv; reps = int(sys.argv[sys.argv.index("--reps") + 1]) if "--reps" in sys.argv else 3
cfg = [("chess", 20), ("mushroom", 5), ("foodmart", 1)] + ([] if quick else [("accidents10", 40), ("accidents10", 20)])
for ds, m in cfg:
    stock = "accidents" if ds.startswith("accidents") else ds
    data = os.path.join(D, ds + "_DBUtility.txt")
    if not os.path.exists(data): print("skip", ds, "(no file)"); continue
    for mode, extra in (("eager", []), ("off", ["-eaecp", "off"])):
        res = {}
        for ver in (old, new):
            ts, es, hs, js, hp = [], [], set(), set(), []
            for _ in range(reps):
                cmd = ["java", "-Xmx2500m", "-cp", ver, "RunOne", "-algo", "MAEI", "-data", data,
                       "-stock", os.path.join(D, stock + "_stock.txt"), "-minae", str(m)] + extra
                o = subprocess.run(cmd, capture_output=True, text=True).stdout
                j = [json.loads(l) for l in o.splitlines() if l.startswith("{")][0]
                ts.append(j["runtime_ms"]); es.append(j.get("eaecs_ms", 0)); hs.add(j["itemset_hash"]); js.add(j["join_count"]); hp.append(j.get("peak_heap_mb", 0))
            res[ver] = (st.median(ts), st.median(es), hs, js, max(hp))
        o, n = res[old], res[new]
        print(f"{ds:12s} minae={m:<3} {mode:5s} | total {o[0]:7.0f} -> {n[0]:7.0f} ms ({o[0]/n[0]:.2f}x) | EAECS {o[1]:6.1f} -> {n[1]:6.1f} ms | heap {o[4]:.0f}->{n[4]:.0f} MB | identical results: {o[2]==n[2] and o[3]==n[3]}", flush=True)
