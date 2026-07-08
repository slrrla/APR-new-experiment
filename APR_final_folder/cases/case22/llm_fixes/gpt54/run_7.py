from qiskit.circuit.library import ZZFeatureMap

# Create the feature map circuit
zz = ZZFeatureMap(feature_dimension=2, entanglement="full", reps=2)

# Safe drawing option that works without matplotlib
print(zz.draw(output="text"))


from qiskit.circuit.library import ZZFeatureMap
import matplotlib.pyplot as plt

zz = ZZFeatureMap(feature_dimension=2, entanglement="full", reps=2)

fig = zz.draw(output="mpl")
plt.show()