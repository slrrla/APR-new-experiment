from qiskit import QuantumRegister, QuantumCircuit
from qiskit.converters import dag_to_circuit, circuit_to_dag
from qiskit.circuit import ControlledGate
from qiskit.dagcircuit import DAGCircuit

# Create a quantum register and a GHZ circuit
qr = QuantumRegister(4, 'qr')
ghz_circuit = QuantumCircuit(3, name='ghz')
ghz_circuit.h(0)
ghz_circuit.cx(0, 1)
ghz_circuit.cx(1, 2)

# Convert GHZ circuit to gate and create a controlled version
ghz = ghz_circuit.to_gate()
cghz = ghz.control(1)

# Create the main circuit and append the controlled GHZ gate
circuit = QuantumCircuit(qr)
circuit.append(cghz, [3] + [0, 1, 2])  # Correctly specify control and target qubits

print("Original Circuit:")
print(circuit)

# Convert circuit to DAG
dag = circuit_to_dag(circuit)

# Iterate through DAG nodes to identify and replace Controlled Gates
for node in dag.topological_op_nodes():
    if isinstance(node.op, ControlledGate):
        controlled_qubits = node.qargs[:node.op.num_ctrl_qubits]
        unctl_dag = DAGCircuit()

        # Add quantum registers to unctl_dag
        for qreg in dag.qregs.values():
            unctl_dag.add_qreg(qreg)

        # Apply the base gate operation to the unctl_dag
        unctl_dag.apply_operation_back(node.op.base_gate,
                                       node.qargs[node.op.num_ctrl_qubits:],
                                       node.op.params)

        # Substitute the controlled gate node with the unctl_dag
        dag.substitute_node_with_dag(node, unctl_dag)

print("Transformed DAG Circuit:")
print(dag_to_circuit(dag))