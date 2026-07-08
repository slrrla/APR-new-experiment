import matplotlib
matplotlib.use('Agg')          # use non-interactive backend on headless systems
from qiskit.circuit.library import ZZFeatureMap
import matplotlib.pyplot as plt

zz = ZZFeatureMap(feature_dimension=2, entanglement='full', reps=2)
fig = zz.draw(output='mpl')   # explicit output arg
fig.savefig('zz_feature_map.png')
