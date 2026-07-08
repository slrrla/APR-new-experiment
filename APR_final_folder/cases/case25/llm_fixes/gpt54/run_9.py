circuit.measure(bit_lst, bit_lst)
  

  print(f'011 - {statevector} - {counts1}', file=f)
  

from qiskit import QuantumCircuit
from qiskit_aer import Aer
from qiskit.visualization import plot_histogram
import matplotlib.pyplot as plt

bit = 3
bit_lst = list(range(bit))

# Base circuit: prepare the quantum state
base_circuit = QuantumCircuit(bit, bit)
base_circuit.reset(0)
base_circuit.reset(1)
base_circuit.reset(2)
base_circuit.x(0)
base_circuit.x(1)
base_circuit.ccx(0, 1, 2)
base_circuit.barrier()

# Optional: draw the circuit
base_circuit.draw(output='mpl')
plt.show()

# --- Statevector simulation: use circuit WITHOUT measurements ---
sv_backend = Aer.get_backend('statevector_simulator')
sv_result = sv_backend.run(base_circuit).result()
statevector = sv_result.get_statevector()
print("Statevector:", statevector)

# --- QASM simulation: use circuit WITH measurements ---
meas_circuit = base_circuit.copy()
meas_circuit.measure(bit_lst, bit_lst)

qasm_backend = Aer.get_backend('qasm_simulator')
qasm_result = qasm_backend.run(meas_circuit, shots=1024).result()
counts1 = qasm_result.get_counts()
print("Counts:", counts1)

with open('result.txt', 'a') as f:
    print(f'111 - {statevector} - {counts1}', file=f)

plot_histogram([counts1], legend=['Simulator'])
plt.show()


  from qiskit_aer import Aer
  

  from qiskit.quantum_info import Statevector
  statevector = Statevector.from_instruction(base_circuit)