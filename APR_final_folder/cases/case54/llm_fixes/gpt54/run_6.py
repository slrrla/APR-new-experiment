from qiskit import QuantumCircuit
from qiskit.providers.aer import AerSimulator
from qiskit.quantum_info import Statevector

sim = AerSimulator(method="statevector")

# Prepare |+++> correctly using H gates
circ = QuantumCircuit(3)
circ.h([0, 1, 2])
circ.save_statevector()

result = sim.run(circ).result()
sv = result.data(0)["statevector"]

print(sv)


from qiskit import QuantumCircuit
from qiskit.providers.aer import AerSimulator
from qiskit.quantum_info import Statevector

sim = AerSimulator(method="statevector")

# Explicit |+++> statevector
plus = Statevector.from_label("+++").data

circ = QuantumCircuit(3)
circ.initialize(plus, [0, 1, 2])
circ.save_statevector()

result = sim.run(circ).result()
sv = result.data(0)["statevector"]

print(sv)