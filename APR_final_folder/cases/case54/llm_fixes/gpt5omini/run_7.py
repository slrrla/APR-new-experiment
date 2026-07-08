
from qiskit import QuantumCircuit
from qiskit.providers.aer import AerSimulator
from qiskit.quantum_info import Statevector

sim = AerSimulator(method='statevector')

circ = QuantumCircuit(3)
# Create a Statevector from the label '+++', then pass its amplitudes to initialize
sv = Statevector.from_label('+++')
circ.initialize(sv.data, circ.qubits)

circ.save_statevector()
result = sim.run(circ).result()
final_sv = result.get_statevector(circ)
print(final_sv)
