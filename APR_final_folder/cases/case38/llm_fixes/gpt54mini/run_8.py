from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator

# Build circuit
q1 = QuantumCircuit(2)
q1.save_statevector(label="initial")
q1.h(0)
q1.save_statevector(label="after_h")
q1.cx(0, 1)
q1.save_statevector(label="after_cx")

# Run on Aer statevector simulator
backend = AerSimulator(method="statevector")
tqc = transpile(q1, backend)
result = backend.run(tqc).result()

# Access saved statevectors
data = result.data(0)
initial = data["initial"]
after_h = data["after_h"]
after_cx = data["after_cx"]

print("Initial:", initial)
print("After H:", after_h)
print("After CX:", after_cx)


  qc.save_statevector()
  result = backend.run(transpile(qc, backend)).result()
  sv = result.get_statevector()