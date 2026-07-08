from qiskit import QuantumCircuit
from qiskit.providers.aer import AerSimulator
import numpy as np

sim = AerSimulator(method='statevector')

amp = np.ones(8) / np.sqrt(8)   # amplitudes for |+++>
circ = QuantumCircuit(3)
circ.initialize(amp, [0, 1, 2])
circ.save_statevector()

result = sim.run(circ).result()
sv = result.get_statevector(circ)
print(sv)
