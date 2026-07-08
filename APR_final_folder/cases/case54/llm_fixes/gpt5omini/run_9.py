
from qiskit import QuantumCircuit
from qiskit.providers.aer import AerSimulator

sim = AerSimulator(method='statevector')

circ = QuantumCircuit(3)
circ.h([0, 1, 2])          # prepare |+>⊗|+>⊗|+>
circ.save_statevector()
result = sim.run(circ).result()
sv = result.get_statevector(circ)
print(sv)
