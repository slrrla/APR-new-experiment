from qiskit import QuantumRegister, QuantumCircuit
from qiskit.converters import dag_to_circuit, circuit_to_dag
from qiskit.circuit import ControlledGate
from qiskit.dagcircuit import DAGCircuit

qr = QuantumRegister(4, 'qr')
ghz_circuit = QuantumCircuit(3, name='ghz')
ghz_circuit.h(0)
ghz_circuit.cx(0, 1)
ghz_circuit.cx(1, 2)

ghz = ghz_circuit.to_gate()
cghz = ghz.control(1)

circuit = QuantumCircuit(qr)
circuit.append(cghz, [3, 1, 0, 2])

print(circuit)

dag = circuit_to_dag(circuit)

for node in dag.topological_op_nodes():
    if isinstance(node.op, ControlledGate):
        num_ctrl = node.op.num_ctrl_qubits
        target_qargs = node.qargs[num_ctrl:]

        unctl_dag = DAGCircuit()

        # Add only the qubits needed by the base gate replacement.
        added_regs = set()
        for qubit in target_qargs:
            if qubit.register not in added_regs:
                unctl_dag.add_qreg(qubit.register)
                added_regs.add(qubit.register)

        unctl_dag.apply_operation_back(
            node.op.base_gate,
            qargs=target_qargs,
            cargs=()
        )

        print(dag_to_circuit(unctl_dag))

        wire_map = {q: q for q in target_qargs}
        dag.remove_op_node(node)
        dag.compose(unctl_dag, qubits=target_qargs)

print(dag_to_circuit(dag))
