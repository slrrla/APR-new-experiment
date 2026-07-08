
from qiskit import QuantumCircuit
from qiskit.providers.aer import AerSimulator
from qiskit.quantum_info import Statevector

sim = AerSimulator(method='statevector')

circ = QuantumCircuit(3)
# Construct the statevector for |+>⊗3 and pass its amplitudes to initialize
sv = Statevector.from_label('+++')        # returns a Statevector object
circ.initialize(sv.data, circ.qubits)     # pass numpy array of amplitudes
circ.save_statevector()

result = sim.run(circ).result()
statevector = result.get_statevector(circ)
print(statevector)
