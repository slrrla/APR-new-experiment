from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator

q1 = QuantumCircuit(2)
q1.save_statevector(label="initial")
q1.h(0)
q1.save_statevector(label="after_h")
q1.cx(0, 1)
q1.save_statevector(label="after_cx")

backend = AerSimulator(method="statevector")
result = backend.run(q1).result()

data = result.data(0)
initial_sv = data["initial"]
after_h_sv = data["after_h"]
after_cx_sv = data["after_cx"]

print("Initial:", initial_sv)
print("After H:", after_h_sv)
print("After CX:", after_cx_sv)
