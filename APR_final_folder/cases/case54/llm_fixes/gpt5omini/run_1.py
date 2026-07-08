
from qiskit import QuantumCircuit
from qiskit.providers.aer import AerSimulator

sim = AerSimulator(method='statevector')

circ = QuantumCircuit(3)
circ.h([0, 1, 2])        # prepare |+> on each qubit
circ.save_statevector()

job = sim.run(circ)
result = job.result()
sv = result.get_statevector(circ)  # or result.get_statevector(0)
print(sv)
