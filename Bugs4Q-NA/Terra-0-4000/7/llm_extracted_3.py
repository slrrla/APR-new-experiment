from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, Aer, execute

q = QuantumRegister(2, name='q')
c = ClassicalRegister(2, name='c')
qc = QuantumCircuit(q, c)

qc.h(q[0])
qc.h(q[1])
qc.cx(q[0], q[1])
qc.measure(q, c)

noise_params = {
    'U': {
        'gate_time': 1,
        'p_depol': 0.001,
        'p_pauli': [0, 0, 0.01],
        'U_error': [
            [[1, 0], [0, 0]],
            [[0, 0], [0.995004165, 0.099833417]]
        ]
    }
}
# Configurations for noise are not typically passed this way; assuming it's designed for a custom backend
# Here we will use a generic Aer backend for execution
backend = Aer.get_backend('qasm_simulator') 

ret = execute(qc, backend, shots=1024).result()
print(ret.get_counts())