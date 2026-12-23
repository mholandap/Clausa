import os
VEL=float(os.environ.get('VEL','1.0'));FPS=60
S0={'41':2.9,'42':2.3,'42b':2.3,'44':1.6,'45':2.5}   # início de cada seg/NN.mp4
P=[('41',3.10,6.90),('41',7.72,9.54),('42',2.80,4.68),('42',4.98,6.34),('42',6.97,8.22),('42b',8.27,11.86),
('44',2.14,4.74),('44',5.38,7.82),('44',8.38,9.05),('44',9.20,12.22),('44',12.38,13.46),('44',13.74,14.80),('44',14.80,16.16),('44',16.16,18.40),('45',3.02,5.84)]
D=[round((b-a)/VEL*FPS) for _,a,b in P];I=[sum(D[:k]) for k in range(len(D)+1)];CAUDA=14;N=I[-1]+CAUDA
def q(k,t):return I[k]+round((t-P[k][1])/VEL*FPS)

SEG=I[2]-313     # quadros a mais segurados no rosto depois de "Madruga"
SEG2=I[6]-721    # quadros a mais: 'antes de você habitar a residência'
