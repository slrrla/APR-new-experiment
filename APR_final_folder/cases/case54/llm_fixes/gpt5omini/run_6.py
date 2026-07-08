from qiskit import QuantumCircuit
from qiskit.providers.aer import AerSimulator

sim = AerSimulator(method='statevector')

circ = QuantumCircuit(3)
circ.h([0, 1, 2])            # put each qubit into |+>
circ.save_statevector()
result = sim.run(circ).result()
sv = result.get_statevector()  # or result.get_statevector(circ) depending on version
