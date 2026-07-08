
from qiskit import QuantumCircuit
from qiskit.providers.aer import AerSimulator
from qiskit.quantum_info import Statevector

sim = AerSimulator(method='statevector')

circ = QuantumCircuit(3)
sv = Statevector.from_label('+++')      # creates the 8-element statevector for |+>^3
circ.initialize(sv.data, [0, 1, 2])    # pass the amplitude array and the target qubits
circ.save_statevector()

result = sim.run(circ).result()
statevec = result.get_statevector()    # obtained saved statevector
print(statevec)
