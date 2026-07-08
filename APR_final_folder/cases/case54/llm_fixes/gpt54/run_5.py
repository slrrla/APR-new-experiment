from qiskit import QuantumCircuit
from qiskit.providers.aer import AerSimulator
from qiskit.quantum_info import Statevector

sim = AerSimulator(method='statevector')

circ = QuantumCircuit(3)
circ.initialize(Statevector.from_label('+++'), [0, 1, 2])
circ.save_statevector()

result = sim.run(circ).result()
sv = result.get_statevector(circ)
