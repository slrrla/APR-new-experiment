
from qiskit import QuantumCircuit
from qiskit.circuit.quantumregister import QuantumRegister
from qiskit.circuit.classicalregister import ClassicalRegister
from qiskit import Aer, execute

def apply_measurement(circ, suffix=''):
    # create a classical register with a unique name per circuit
    c = ClassicalRegister(len(circ.qubits), 'c' + suffix)
    meas = QuantumCircuit(circ.qregs[0], c, name=circ.name + '_meas' + suffix)
    meas.barrier(circ.qubits)
    meas.measure(circ.qubits, c)
    return circ + meas

qr = QuantumRegister(4)
circ = QuantumCircuit(qr)
for i in range(4):
    for j in range(i+1, 4):
        circ.cx(i, j)

# create separate circuits with unique classical-register names
circuits = [apply_measurement(circ, suffix=str(i)) for i in range(3)]
num_shots = int(1e6)

backend = Aer.get_backend('qasm_simulator')
backend_options = {'method': 'automatic', 'max_parallel_threads': 1,
                   'max_parallel_experiments': 1, 'max_parallel_shots': 1}
noiseless_qasm_result = execute(circuits, backend, shots=num_shots,
                                backend_options=backend_options).result()
print(noiseless_qasm_result)

backend = Aer.get_backend('qasm_simulator')
backend_options = {'method': 'automatic', 'max_parallel_threads': 1,
                   'max_parallel_experiments': 3, 'max_parallel_shots': 1}
noiseless_qasm_result = execute(circuits, backend, shots=num_shots,
                                backend_options=backend_options).result()
print(noiseless_qasm_result)
