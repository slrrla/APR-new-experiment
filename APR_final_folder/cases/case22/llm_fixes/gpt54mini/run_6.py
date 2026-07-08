from qiskit.circuit.library import ZZFeatureMap

# Create the feature map
zz = ZZFeatureMap(2, entanglement="full", reps=2)

# Draw the circuit using the 'text' output option if 'mpl' fails
try:
    zz.draw("mpl")
except Exception as e:
    print(f"Could not draw with mpl: {e}. Drawing with text instead.")
    print(zz.draw("text"))