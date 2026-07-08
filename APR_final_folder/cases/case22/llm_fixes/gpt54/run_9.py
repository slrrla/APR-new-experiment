zz.draw("mpl")


from qiskit.circuit.library import ZZFeatureMap

zz = ZZFeatureMap(feature_dimension=2, entanglement="full", reps=2)

# Safe option that works without Matplotlib
print(zz.draw(output="text"))


from qiskit.circuit.library import ZZFeatureMap

zz = ZZFeatureMap(feature_dimension=2, entanglement="full", reps=2)

fig = zz.draw(output="mpl")
fig.show()