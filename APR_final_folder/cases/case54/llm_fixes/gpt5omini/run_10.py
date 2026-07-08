from qiskit import QuantumCircuit
from qiskit.providers.aer import AerSimulator
from qiskit.quantum_info import Statevector

sim = AerSimulator(method='statevector')

circ = QuantumCircuit(3)
sv_label = Statevector.from_label('+++')         # create the 3-qubit |+>⊗|+>⊗|+> statevector
circ.initialize(sv_label.data, circ.qubits)      # initialize requires array-like amplitudes
circ.save_statevector()

result = sim.run(circ).result()
statevector = result.get_statevector(circ)
print(statevector)
