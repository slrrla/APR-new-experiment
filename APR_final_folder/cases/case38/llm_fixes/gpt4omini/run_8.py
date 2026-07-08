from qiskit import QuantumCircuit, Aer, execute

q1 = QuantumCircuit(2)
q1.save_statevector(label='state0')  # Save initial state
q1.h(0)
q1.save_statevector(label='state1')  # Save state after Hadamard
q1.cx(0, 1)
q1.save_statevector(label='state2')  # Save state after CNOT (also a final state)

# Execute the circuit and get results
job = execute(q1, backend=Aer.get_backend('aer_simulator'), shots=1024)
result = job.result()

# Retrieve the statevectors
state0 = result.get_statevector('state0')
state1 = result.get_statevector('state1')
state2 = result.get_statevector('state2')

print("Initial state:", state0)
print("State after Hadamard:", state1)
print("State after CNOT:", state2)