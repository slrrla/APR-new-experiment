import qiskit as qk
#from qiskit import Aer
from qiskit_aer import Aer #Saumya: Add due to compatibility issues for 1.0.0 and 1.1.1

my_backend = Aer.get_backend("qasm_simulator")
qr = qk.QuantumRegister(2)
cr = qk.ClassicalRegister(2)
qc = qk.QuantumCircuit(qr,cr)
print(qc.h(qr[0]))
measure_Z = qk.QuantumCircuit(qr,cr)
print(measure_Z.measure(qr,cr))
measure_X = qk.QuantumCircuit(qr,cr)
#test_Z = qc + measure_Z
#test_X = qc + measure_X
test_Z = qc.compose(measure_Z)   #Saumya: Add due to 0.45 compatibility issue
test_X = qc.compose(measure_X)   #Saumya: Add due to 0.45 compatibility issue

#job_1 = qk.execute([test_Z,test_X],backend='my_backend',shots=1000)
job_1 = my_backend.run([test_Z,test_X],backend='my_backend',shots=1000) #Saumya: Add due to compatibility issues for 1.0.0 and 1.1.1
result_1 = job_1.result()
result_1.get_counts(test_Z)
