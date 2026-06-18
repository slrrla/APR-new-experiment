from qiskit import *
#from qiskit.visualization import plot_histogram
from qiskit_ibm_runtime.visualization import plot_histogram
from qiskit_aer import Aer  #Saumya: Import added for compatibilty issues for 100 and 11 versions
qc = QuantumCircuit(4, 4)
qc.cx(3, 1)
qc.cx(1, 0)
qc.cx(0, 1)
qc.ccx(3, 2, 1)
qc.cx(1, 2)
qc.cx(3, 2)
qc.measure(0, 0)
qc.measure(1, 1)
qc.measure(2, 2)
qc.measure(3, 3)
#job = execute(qc, backend = Aer.get_backend('qasm_simulator'), shots=1024)
job = Aer.get_backend('qasm_simulator').run(qc, shots=1024) #Saumya: commented out and added for compatibilty issues for 100 and 111
result = job.result()
count = result.get_counts()
plot_histogram(count) 