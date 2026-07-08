from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator

q1 = QuantumCircuit(2)
q1.save_statevector(label='initial')
q1.h(0)
q1.save_statevector(label='after_h')
q1.cx(0, 1)
q1.save_statevector(label='final')

backend = AerSimulator()
tq1 = transpile(q1, backend)
result = backend.run(tq1, shots=1024).result()

data = result.data(0)
initial_sv = data['initial']
after_h_sv = data['after_h']
final_sv = data['final']

print(initial_sv)
print(after_h_sv)
print(final_sv)
