
from qiskit import QuantumCircuit, Aer, execute

# build a single-qubit circuit
qc = QuantumCircuit(1)

qc.x(0)                     # X on qubit 0
qc.delay(1, 0, unit='us')  # 1 microsecond idle (use delay, not wait)
qc.rx(3.1416, 0)            # Rx(pi) on qubit 0

backend = Aer.get_backend('statevector_simulator')
job = execute(qc, backend)
result = job.result()
state = result.get_statevector(qc)   # don't pass 'decimals' unless your version supports it
print(state)
