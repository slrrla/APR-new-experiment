OPENQASM 2.0;
include "qelib1.inc";
gate mcphase(param0) q0,q1 { cp(pi/4) q0,q1; }
gate ccontrolled_phase_0_7853981633974483_1 q0,q1 { mcphase(pi/4) q0,q1; }
gate mcphase_1915970676016(param0) q0,q1 { cp(pi/2) q0,q1; }
gate ccontrolled_phase_0_7853981633974483_2 q0,q1 { mcphase_1915970676016(pi/2) q0,q1; }
gate mcphase_1915971143088(param0) q0,q1 { cp(pi) q0,q1; }
gate ccontrolled_phase_0_7853981633974483_4 q0,q1 { mcphase_1915971143088(pi) q0,q1; }
qreg q[4];
ccontrolled_phase_0_7853981633974483_1 q[0],q[3];
ccontrolled_phase_0_7853981633974483_2 q[1],q[3];
ccontrolled_phase_0_7853981633974483_4 q[2],q[3];
