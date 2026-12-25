import subprocess, sys, time, statistics
programa = sys.argv[1]
tiempos = []
for _ in range(10):
    inicio = time.perf_counter()
    subprocess.run([sys.executable, programa], check=True, stdout=subprocess.DEVNULL)
    tiempos.append((time.perf_counter() - inicio) * 1000)
print(programa, " ".join(f"{t:.1f}" for t in tiempos), f"media {statistics.mean(tiempos):.1f} ± {statistics.stdev(tiempos):.1f} ms")
