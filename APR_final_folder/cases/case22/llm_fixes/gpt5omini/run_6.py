from qiskit.circuit.library import ZZFeatureMap
import matplotlib.pyplot as plt

zz = ZZFeatureMap(feature_dimension=2, entanglement="full", reps=2)
fig = zz.draw(output="mpl")   # returns a matplotlib.figure.Figure
plt.show()                    # ensure the figure is displayed in scripts
