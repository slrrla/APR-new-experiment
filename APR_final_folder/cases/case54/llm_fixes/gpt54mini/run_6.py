from qiskit import QuantumCircuit
from qiskit.providers.aer import AerSimulator

sim = AerSimulator(method='statevector')

# Prepare |+++> = H^{\otimes 3} |000>
circ = QuantumCircuit(3)
circ.h([0, 1, 2])
circ.save_statevector()

result = sim.run(circ).result()
sv = result.get_statevector(circ)

print(sv)


from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector

circ = QuantumCircuit(3)
circ.h([0, 1, 2])

sv = Statevector.from_instruction(circ)
print(sv)