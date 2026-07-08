circuit.measure(bit_lst, bit_lst)
  

  print(f'011 - {statevector} - {counts1}', file=f)
  

from qiskit import QuantumCircuit
from qiskit_aer import Aer
from qiskit.visualization import plot_histogram

bit = 3
bit_lst = list(range(bit))

# Build circuit without measurement for statevector simulation
circuit = QuantumCircuit(bit, bit)
circuit.reset(0)
circuit.reset(1)
circuit.reset(2)
circuit.x(0)
circuit.x(1)
circuit.ccx(0, 1, 2)
circuit.barrier()

# Optional: draw the circuit
circuit.draw(output='mpl')

# Statevector simulation: use circuit WITHOUT measurement
sv_backend = Aer.get_backend('statevector_simulator')
sv_result = sv_backend.run(circuit).result()
statevector = sv_result.get_statevector()
print(statevector)

# Create a separate measured circuit for counts
meas_circuit = circuit.copy()
meas_circuit.measure(bit_lst, bit_lst)

qasm_backend = Aer.get_backend('qasm_simulator')
qasm_result = qasm_backend.run(meas_circuit, shots=1024).result()
counts1 = qasm_result.get_counts()
print(counts1)

with open('result.txt', 'a') as f:
    print(f'111 - {statevector} - {counts1}', file=f)

plot_histogram([counts1], legend=['Simulator'])


  backend.run(circuit)