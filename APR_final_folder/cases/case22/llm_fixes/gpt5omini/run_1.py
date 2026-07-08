
import matplotlib
# use a non-interactive backend in headless environments (do this before importing pyplot)
matplotlib.use("Agg")

from qiskit.circuit.library import ZZFeatureMap

zz = ZZFeatureMap(2, entanglement="full", reps=2)
fig = zz.draw(output="mpl")   # explicitly name the output argument
# save the resulting Matplotlib Figure to a file
fig.savefig("zz_feature_map.png")
