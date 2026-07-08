from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator

q1 = QuantumCircuit(2)
q1.save_statevector(label="sv_0")
q1.h(0)
q1.save_statevector(label="sv_1")
q1.cx(0, 1)
q1.save_statevector(label="sv_2")

backend = AerSimulator()
tqc = transpile(q1, backend)
result = backend.run(tqc).result()

data = result.data(0)
statevector_0 = data["sv_0"]
statevector_1 = data["sv_1"]
statevector_2 = data["sv_2"]
