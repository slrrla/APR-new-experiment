from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator

q1 = QuantumCircuit(2)
q1.save_statevector(label="initial")
q1.h(0)
q1.save_statevector(label="after_h")
q1.cx(0, 1)
q1.save_statevector(label="after_cx")

backend = AerSimulator(method="statevector")
tq1 = transpile(q1, backend)
result = backend.run(tq1).result()

data = result.data(0)
initial = data["initial"]
after_h = data["after_h"]
after_cx = data["after_cx"]

print(initial)
print(after_h)
print(after_cx)
