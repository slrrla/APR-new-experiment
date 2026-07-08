from qiskit import QuantumCircuit, transpile
from qiskit_aer import Aer

q1 = QuantumCircuit(2)
q1.save_statevector(label='initial')
q1.h(0)
q1.save_statevector(label='after_h')
q1.cx(0, 1)
q1.save_statevector(label='after_cx')

backend = Aer.get_backend('aer_simulator')
qc = transpile(q1, backend)
result = backend.run(qc).result()

initial_sv = result.data(0)['initial']
after_h_sv = result.data(0)['after_h']
after_cx_sv = result.data(0)['after_cx']

print("Initial:", initial_sv)
print("After H:", after_h_sv)
print("After CX:", after_cx_sv)
