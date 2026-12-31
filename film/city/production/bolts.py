# SPDX-License-Identifier: MIT
for sign in [1,-1]:
 for i in range(ix(1080),ix(1152),8):
  p=road(i,sign*(W[i]-.096))
  d=np.r_[T[i],0];n=np.r_[L[i]*-sign,0]
  for layer in [.0,.335]:
   for h in [.17,.34]:
    for dl in [-.047,.047]:
     q=p+up*(layer+h)+dl*d
     for j in range(10):
      def cap(t,q=q,d=d):return q+.020*(d*cos(t)+up*sin(t))
      a0=j*tau/10
      face('silver',cap(a0),cap(a0+tau/10),q+n*.012)
    if rand.random()<.65:
     q=p+n*(-.017)+up*(layer+h+.016)
     for j in range(6):
      q1=q+d*rand.uniform(.093,.272)+up*rand.uniform(-.002,.002)
      face('silver',q,q1,q1+.0025*up,q+.002*up)
      q=q1
