from qiskit.circuit.library import RealAmplitudes

ansatz = RealAmplitudes(num_qubits=1, reps=1)

# Modern Qiskit does not use qiskit.opflow.gradients.Gradient for this.
# If you just want to verify the circuit is parameterized:
print(ansatz.parameters)
