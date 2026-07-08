from qiskit import QuantumCircuit
from qiskit.providers.aer import AerSimulator

sim = AerSimulator(method='statevector')

# Prepare |+>^⊗3 correctly
circ = QuantumCircuit(3)
circ.h([0, 1, 2])
circ.save_statevector()

result = sim.run(circ).result()
sv = result.data(0)['statevector']

print(sv)


from qiskit import QuantumCircuit
from qiskit.providers.aer import AerSimulator
import numpy as np

sim = AerSimulator(method='statevector')

# |+>^⊗3 = uniform superposition over 8 basis states
amps = np.ones(8, dtype=complex) / np.sqrt(8)

circ = QuantumCircuit(3)
circ.initialize(amps, [0, 1, 2])
circ.save_statevector()

result = sim.run(circ).result()
sv = result.data(0)['statevector']

print(sv)


  result.data(0)['statevector']