circ.h([0, 1, 2])


from qiskit import QuantumCircuit
from qiskit.providers.aer import AerSimulator

sim = AerSimulator(method='statevector')

circ = QuantumCircuit(3)

# Prepare |+++> = H on each qubit
circ.h([0, 1, 2])

# Save the final statevector
circ.save_statevector()

result = sim.run(circ).result()
sv = result.data(0)['statevector']

print(sv)


from qiskit import QuantumCircuit
from qiskit.providers.aer import AerSimulator
from qiskit.quantum_info import Statevector

sim = AerSimulator(method='statevector')

circ = QuantumCircuit(3)
circ.h([0, 1, 2])
circ.save_statevector()

result = sim.run(circ).result()
sv = result.data(0)['statevector']

expected = Statevector.from_instruction(circ.remove_final_measurements(inplace=False))
print("Simulated:", sv)
print("Expected :", expected)