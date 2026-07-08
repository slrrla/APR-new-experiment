from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator

q1 = QuantumCircuit(2)
q1.save_statevector(label="init")
q1.h(0)
q1.save_statevector(label="after_h")
q1.cx(0, 1)
q1.save_statevector(label="final")

backend = AerSimulator()
result = backend.run(q1).result()

data = result.data(0)
sv_init = data["init"]
sv_after_h = data["after_h"]
sv_final = data["final"]

print(sv_init)
print(sv_after_h)
print(sv_final)
