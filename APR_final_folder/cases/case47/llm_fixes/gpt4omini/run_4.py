from qiskit import *
from qiskit.providers.aer import *

n = 3
q = QuantumRegister(n)
c = ClassicalRegister(n)
qc = QuantumCircuit(q, c, name="circuit")
qc.x(0)
qc.measure([1, 0, 2], [1, 0, 2])

# Use the StatevectorSimulator instead of QasmSimulator 
BACKEND_OPTS_SV = {"method": "statevector"}
res_SV = execute(qc, StatevectorSimulator(), backend_options=BACKEND_OPTS_SV).result()
print("statevector = " + str(res_SV.get_statevector()))