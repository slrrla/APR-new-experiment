from qiskit.circuit.library import ZZFeatureMap

# safer to use the named argument
zz = ZZFeatureMap(feature_dimension=2, entanglement="full", reps=2)

# draw with the matplotlib backend (returns a matplotlib Figure)
fig = zz.draw(output="mpl")   # or zz.draw("mpl")

# In Jupyter display the figure (Jupyter will also render the returned Figure automatically)
fig
