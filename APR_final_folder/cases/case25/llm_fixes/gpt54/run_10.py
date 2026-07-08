circuit.measure(bit_lst, bit_lst)
  

  print(f'011 - {statevector} - {counts1}', file=f)
  

from qiskit import QuantumCircuit
from qiskit_aer import Aer
from qiskit.visualization import plot_histogram
import matplotlib.pyplot as plt

bit = 3
bit_lst = list(range(bit))

# Build circuit for statevector simulation (no measurements)
circuit_sv = QuantumCircuit(bit)
circuit_sv.reset(0)
circuit_sv.reset(1)
circuit_sv.reset(2)
circuit_sv.x(0)
circuit_sv.x(1)
circuit_sv.ccx(0, 1, 2)

# Statevector simulation
sv_backend = Aer.get_backend('statevector_simulator')
sv_result = sv_backend.run(circuit_sv).result()
statevector = sv_result.get_statevector()

print("Statevector:", statevector)

# Build separate circuit for counts simulation (with measurements)
circuit_qasm = QuantumCircuit(bit, bit)
circuit_qasm.reset(0)
circuit_qasm.reset(1)
circuit_qasm.reset(2)
circuit_qasm.x(0)
circuit_qasm.x(1)
circuit_qasm.ccx(0, 1, 2)
circuit_qasm.barrier()
circuit_qasm.measure(bit_lst, bit_lst)

# QASM simulation
qasm_backend = Aer.get_backend('qasm_simulator')
qasm_result = qasm_backend.run(circuit_qasm, shots=1024).result()
counts1 = qasm_result.get_counts()

print("Counts:", counts1)

# Optional draw
circuit_qasm.draw(output='mpl')
plt.show()

with open('result.txt', 'a') as f:
    print(f'111 - {statevector} - {counts1}', file=f)

plot_histogram([counts1], legend=['Simulator'])
plt.show()


    from qiskit_aer import Aer
    

  from qiskit.quantum_info import Statevector
  statevector = Statevector.from_instruction(circuit_sv)