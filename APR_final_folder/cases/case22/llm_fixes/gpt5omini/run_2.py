
from qiskit_machine_learning.circuit.library import ZZFeatureMap
zz = ZZFeatureMap(feature_dimension=2, entanglement="full", reps=2)
# Use explicit keyword and ensure matplotlib is installed in the environment
fig = zz.draw(output="mpl")

# (If you are in a non-interactive script and want to show/save the figure:)
# import matplotlib.pyplot as plt
# plt.show()
# or fig.savefig("zz_feature_map.png")
