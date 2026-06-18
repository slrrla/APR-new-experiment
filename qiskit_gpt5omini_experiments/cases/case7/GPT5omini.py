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
        # number of control qubits
        num_ctrl = node.op.num_ctrl_qubits

        # Create a fresh DAG and add registers with same names/sizes
        unctl_dag = DAGCircuit()
        for qreg in dag.qregs.values():
            # create a new QuantumRegister with same name and size
            unctl_dag.add_qreg(QuantumRegister(qreg.size, qreg.name))

        # Map original qargs -> qargs that belong to unctl_dag
        mapped_qargs = []
        for q in node.qargs[num_ctrl:]:
            # q.register.name and q.index identify this qubit in the register
            reg_name = q.register.name
            idx = q.index
            mapped_qargs.append(unctl_dag.qregs[reg_name][idx])

        # Apply the base (uncontrolled) gate to the mapped qubits
        unctl_dag.apply_operation_back(node.op.base_gate, mapped_qargs, node.op.params)

        print(dag_to_circuit(unctl_dag))
        dag.substitute_node_with_dag(node, unctl_dag)

print(dag_to_circuit(dag))
