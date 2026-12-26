v {xschem version=3.4.6 file_version=1.2}
G {}
K {}
V {}
S {}
E {}
T {SG13G2    /    LV CMOS INVERTER} 60 -470 0 0 0.4 0.4 {layer=4}
T {Four-terminal core    |    1.2 V nominal} 60 -430 0 0 0.25 0.25 {}
N 80 -220 160 -220 {lab=VIN}
N 160 -300 160 -220 {lab=VIN}
N 160 -220 160 -140 {lab=VIN}
N 160 -300 220 -300 {lab=VIN}
N 160 -140 220 -140 {lab=VIN}
N 260 -270 260 -220 {lab=VOUT}
N 260 -220 260 -170 {lab=VOUT}
N 260 -220 480 -220 {lab=VOUT}
N 260 -380 260 -330 {lab=VDD}
N 260 -110 260 -60 {lab=VSS}
N 260 -300 420 -300 {lab=VDD}
N 420 -380 420 -300 {lab=VDD}
N 260 -380 420 -380 {lab=VDD}
N 260 -140 420 -140 {lab=VSS}
N 420 -140 420 -60 {lab=VSS}
N 260 -60 420 -60 {lab=VSS}
C {devices/ipin.sym} 80 -220 0 0 {name=p1 lab=VIN}
C {devices/opin.sym} 480 -220 0 0 {name=p2 lab=VOUT}
C {devices/iopin.sym} 260 -380 0 1 {name=p3 lab=VDD}
C {devices/iopin.sym} 260 -60 0 1 {name=p4 lab=VSS}
C {sg13g2_pr/sg13_lv_pmos.sym} 240 -300 0 0 {name=MP w=2.1u l=0.13u ng=1 m=1 mm_ok=0 model=sg13_lv_pmos spiceprefix=X}
C {sg13g2_pr/sg13_lv_nmos.sym} 240 -140 0 0 {name=MN w=1u l=0.13u ng=1 m=1 mm_ok=0 model=sg13_lv_nmos spiceprefix=X}
