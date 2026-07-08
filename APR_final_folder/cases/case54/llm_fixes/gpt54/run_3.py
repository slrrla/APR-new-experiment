from qiskit import QuantumCircuit
from qiskit.providers.aer import AerSimulator
import numpy as np

sim = AerSimulator(method='statevector')

circ = QuantumCircuit(3)
amp = np.ones(2**3) / np.sqrt(2**3)
circ.initialize(amp, [0, 1, 2])
circ.save_statevector()

result = sim.run(circ).result()
sv = result.get_statevector(circ)
print(sv)
