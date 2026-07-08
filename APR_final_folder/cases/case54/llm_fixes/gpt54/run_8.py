from qiskit import QuantumCircuit
from qiskit.providers.aer import AerSimulator

sim = AerSimulator(method="statevector")

# Prepare |+++> by applying H to each qubit
circ = QuantumCircuit(3)
circ.h([0, 1, 2])
circ.save_statevector()

result = sim.run(circ).result()
sv = result.get_statevector(circ)

print(sv)


from qiskit import QuantumCircuit
from qiskit.providers.aer import AerSimulator
from qiskit.quantum_info import Statevector

sim = AerSimulator(method="statevector")

# Explicitly build the |+++> statevector
target_sv = Statevector.from_label("000").evolve(
    QuantumCircuit(3).h([0, 1, 2]) if False else None
)


from qiskit import QuantumCircuit
from qiskit.providers.aer import AerSimulator
from qiskit.quantum_info import Statevector

sim = AerSimulator(method="statevector")

prep = QuantumCircuit(3)
prep.h([0, 1, 2])
target_sv = Statevector.from_instruction(prep)

circ = QuantumCircuit(3)
circ.initialize(target_sv.data, [0, 1, 2])
circ.save_statevector()

result = sim.run(circ).result()
sv = result.get_statevector(circ)

print(sv)