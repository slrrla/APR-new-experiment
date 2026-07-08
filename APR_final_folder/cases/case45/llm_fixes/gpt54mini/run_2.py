from qiskit.circuit.library import RealAmplitudes

ansatz = RealAmplitudes(num_qubits=1, reps=1)
params = ansatz.parameters

# Use the circuit directly; bind parameters before evaluation if needed
bound_ansatz = ansatz.assign_parameters({params[0]: 0.1, params[1]: 0.2})
print(bound_ansatz)
