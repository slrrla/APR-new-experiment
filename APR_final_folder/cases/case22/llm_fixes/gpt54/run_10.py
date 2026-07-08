zz = ZZFeatureMap(2, entanglement="full", reps=2)


zz.draw("mpl")


from qiskit.circuit.library import ZZFeatureMap

# Build the feature map
zz = ZZFeatureMap(feature_dimension=2, entanglement="full", reps=2)

# Safe, dependency-light rendering
print(zz.draw(output="text"))


from qiskit.circuit.library import ZZFeatureMap
import matplotlib.pyplot as plt

zz = ZZFeatureMap(feature_dimension=2, entanglement="full", reps=2)

fig = zz.draw(output="mpl")
plt.show()