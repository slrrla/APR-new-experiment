from qiskit.circuit.library import ZZFeatureMap

zz = ZZFeatureMap(2, entanglement="full", reps=2)

# Preferred: use matplotlib drawer (requires matplotlib installed)
try:
    zz.draw("mpl")
except Exception:
    # Fallback to text drawer if matplotlib is not available
    print(zz.draw("text"))
