from qiskit import QuantumRegister, QuantumCircuit
from qiskit.converters import dag_to_circuit, circuit_to_dag
from qiskit.circuit import ControlledGate
from qiskit.dagcircuit import DAGCircuit

# Define a quantum register with 4 qubits
qr = QuantumRegister(4, 'qr')
ghz_circuit = QuantumCircuit(3, name='ghz')
ghz_circuit.h(0)
ghz_circuit.cx(0, 1)
ghz_circuit.cx(1, 2)
ghz = ghz_circuit.to_gate()
cghz = ghz.control(1)

# Create a quantum circuit with the correct number of qubits
circuit = QuantumCircuit(qr)
circuit.append(cghz, [0, 1, 2, 3])  # Correctly using four qubit indices

print(circuit)

dag = circuit_to_dag(circuit)
for node in dag.topological_op_nodes():
    if isinstance(node.op, ControlledGate):
        controlled_qubits = node.qargs[:node.op.num_ctrl_qubits]
        unctl_dag = DAGCircuit()
        for qreg in dag.qregs.values():
            unctl_dag.add_qreg(qreg)

        # Apply the base gate of the controlled gate
        unctl_dag.apply_operation_back(node.op.base_gate,
                                       node.qargs[node.op.num_ctrl_qubits:],
                                       node.op.params)
        # Substitute the original node with the unital DAG
        dag.substitute_node_with_dag(node, unctl_dag)

print(dag_to_circuit(dag))