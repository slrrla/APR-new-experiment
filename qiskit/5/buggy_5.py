from qiskit import *
#backend = Aer.get_backend('qasm_simulator_py')
from qiskit.qasm2 import dumps

qasm = '''OPENQASM 2.0;
include "qelib1.inc";
qreg q[1];
creg c[1];
measure q -> c;'''
qc = QuantumCircuit()
qc.from_qasm_str(qasm)

#print( qc.qasm() )  This is the actual line changed it to print( dumps(qc) ) for compatibility issues
print( dumps(qc) )   