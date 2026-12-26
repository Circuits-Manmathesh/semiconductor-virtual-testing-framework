v {xschem version=3.4.6 file_version=1.2}
G {}
K {}
V {}
S {}
E {}
T {SG13G2 CMOS OUTPUT DRIVER} 30 -460 0 0 0.4 0.4 {}
C {sg13g2_pr/sg13_lv_nmos.sym} 220 -160 0 0 {name=Mn0 w=0.5u l=0.13u ng=1 m=1 mm_ok=0 model=sg13_lv_nmos spiceprefix=X}
C {devices/lab_pin.sym} 200 -160 0 0 {name=l0_-20_0 lab=VIN}
C {devices/lab_pin.sym} 240 -160 0 0 {name=l0_20_0 lab=VSS}
C {devices/lab_pin.sym} 240 -190 0 0 {name=l0_20_-30 lab=N1}
C {devices/lab_pin.sym} 240 -130 0 0 {name=l0_20_30 lab=VSS}
C {sg13g2_pr/sg13_lv_pmos.sym} 220 -320 0 0 {name=Mp0 w=0.72u l=0.13u ng=1 m=1 mm_ok=0 model=sg13_lv_pmos spiceprefix=X}
C {devices/lab_pin.sym} 200 -320 0 0 {name=l1_-20_0 lab=VIN}
C {devices/lab_pin.sym} 240 -320 0 0 {name=l1_20_0 lab=VDD}
C {devices/lab_pin.sym} 240 -290 0 0 {name=l1_20_30 lab=N1}
C {devices/lab_pin.sym} 240 -350 0 0 {name=l1_20_-30 lab=VDD}
C {sg13g2_pr/sg13_lv_nmos.sym} 580 -160 0 0 {name=Mn1 w=1.617u l=0.13u ng=1 m=1 mm_ok=0 model=sg13_lv_nmos spiceprefix=X}
C {devices/lab_pin.sym} 560 -160 0 0 {name=l2_-20_0 lab=N1}
C {devices/lab_pin.sym} 600 -160 0 0 {name=l2_20_0 lab=VSS}
C {devices/lab_pin.sym} 600 -190 0 0 {name=l2_20_-30 lab=N2}
C {devices/lab_pin.sym} 600 -130 0 0 {name=l2_20_30 lab=VSS}
C {sg13g2_pr/sg13_lv_pmos.sym} 580 -320 0 0 {name=Mp1 w=2.328u l=0.13u ng=1 m=1 mm_ok=0 model=sg13_lv_pmos spiceprefix=X}
C {devices/lab_pin.sym} 560 -320 0 0 {name=l3_-20_0 lab=N1}
C {devices/lab_pin.sym} 600 -320 0 0 {name=l3_20_0 lab=VDD}
C {devices/lab_pin.sym} 600 -290 0 0 {name=l3_20_30 lab=N2}
C {devices/lab_pin.sym} 600 -350 0 0 {name=l3_20_-30 lab=VDD}
C {sg13g2_pr/sg13_lv_nmos.sym} 940 -160 0 0 {name=Mn2 w=4.021u l=0.13u ng=1 m=1 mm_ok=0 model=sg13_lv_nmos spiceprefix=X}
C {devices/lab_pin.sym} 920 -160 0 0 {name=l4_-20_0 lab=N2}
C {devices/lab_pin.sym} 960 -160 0 0 {name=l4_20_0 lab=VSS}
C {devices/lab_pin.sym} 960 -190 0 0 {name=l4_20_-30 lab=N3}
C {devices/lab_pin.sym} 960 -130 0 0 {name=l4_20_30 lab=VSS}
C {sg13g2_pr/sg13_lv_pmos.sym} 940 -320 0 0 {name=Mp2 w=5.79u l=0.13u ng=1 m=1 mm_ok=0 model=sg13_lv_pmos spiceprefix=X}
C {devices/lab_pin.sym} 920 -320 0 0 {name=l5_-20_0 lab=N2}
C {devices/lab_pin.sym} 960 -320 0 0 {name=l5_20_0 lab=VDD}
C {devices/lab_pin.sym} 960 -290 0 0 {name=l5_20_30 lab=N3}
C {devices/lab_pin.sym} 960 -350 0 0 {name=l5_20_-30 lab=VDD}
C {sg13g2_pr/sg13_lv_nmos.sym} 1300 -160 0 0 {name=Mn3 w=10u l=0.13u ng=3 m=1 mm_ok=0 model=sg13_lv_nmos spiceprefix=X}
C {devices/lab_pin.sym} 1280 -160 0 0 {name=l6_-20_0 lab=N3}
C {devices/lab_pin.sym} 1320 -160 0 0 {name=l6_20_0 lab=VSS}
C {devices/lab_pin.sym} 1320 -190 0 0 {name=l6_20_-30 lab=VOUT}
C {devices/lab_pin.sym} 1320 -130 0 0 {name=l6_20_30 lab=VSS}
C {sg13g2_pr/sg13_lv_pmos.sym} 1300 -320 0 0 {name=Mp3 w=14.4u l=0.13u ng=3 m=1 mm_ok=0 model=sg13_lv_pmos spiceprefix=X}
C {devices/lab_pin.sym} 1280 -320 0 0 {name=l7_-20_0 lab=N3}
C {devices/lab_pin.sym} 1320 -320 0 0 {name=l7_20_0 lab=VDD}
C {devices/lab_pin.sym} 1320 -290 0 0 {name=l7_20_30 lab=VOUT}
C {devices/lab_pin.sym} 1320 -350 0 0 {name=l7_20_-30 lab=VDD}
C {devices/ipin.sym} 80 -320 0 0 {name=p0 lab=VIN}
C {devices/opin.sym} 80 -260 0 0 {name=p1 lab=VOUT}
C {devices/iopin.sym} 80 -200 0 0 {name=p2 lab=VDD}
C {devices/iopin.sym} 80 -140 0 0 {name=p3 lab=VSS}
