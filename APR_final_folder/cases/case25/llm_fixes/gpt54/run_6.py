{'111': shots}


circuit.measure(bit_lst, bit_lst)


from qiskit import QuantumCircuit
from qiskit_aer import Aer
from qiskit.visualization import plot_histogram
import matplotlib.pyplot as plt

bit = 3
bit_lst = list(range(bit))

# -------------------------
# Circuit for statevector
# -------------------------
sv_circuit = QuantumCircuit(bit)
sv_circuit.reset(0)
sv_circuit.reset(1)
sv_circuit.reset(2)
sv_circuit.x(0)
sv_circuit.x(1)
sv_circuit.ccx(0, 1, 2)

# Get statevector from circuit without measurement
sv_backend = Aer.get_backend('statevector_simulator')
sv_result = sv_backend.run(sv_circuit).result()
statevector = sv_result.get_statevector()

print("Statevector:", statevector)

# -------------------------
# Circuit for counts
# -------------------------
meas_circuit = QuantumCircuit(bit, bit)
meas_circuit.reset(0)
meas_circuit.reset(1)
meas_circuit.reset(2)
meas_circuit.x(0)
meas_circuit.x(1)
meas_circuit.ccx(0, 1, 2)
meas_circuit.barrier()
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
  

  from qiskit import Aer
  

  backend.run(circuit)
  

  circuit.save_statevector()
  result = backend.run(circuit).result()
  statevector = result.get_statevector()