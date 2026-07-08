from qiskit.circuit.library import ZZFeatureMap
from qiskit.visualization import plot_bloch_multivector
from qiskit import Aer, execute

# Create the ZZFeatureMap
zz = ZZFeatureMap(2, entanglement="full", reps=2)

# Uncomment the following line if matplotlib is installed
# zz.draw('mpl')

# Alternatively, you can visualize the circuit in a different way if matplotlib is not available
print(zz)  # This will print a text representation of the circuit