import numpy as np
import matplotlib.pyplot as plt
from numpy.fft import fft, ifft

sr=int(2e6)
BW=100_000
filename=str(1760387359)
fftsize=1024

rec = np.fromfile(open('/home/magyar-gabor-balazs/Documents/programing_files/gnu_projects/Meteor/output/'+filename), dtype=np.complex64)
np.pad(rec,(0,len(rec)%(fftsize)),'constant')

f=np.split(rec,len(rec)/fftsize)
F=fft(f[1])
print(len(F))
plt.plot(F)
plt.show()
# for i in range(int(len(rec)/fftsize)):
#     F = fft(f[i])
#     N = len(F)
#     n = np.arange(N)
#     T = N/sr
#     freq = n/T*len(rec)/fftsize
#     yl=max(F)

#     plt.figure(figsize = (12, 6))
#     plt.subplot(121)

#     plt.plot(freq, F, 'b')
#     plt.xlabel('Freq (Hz)')
#     plt.ylabel('FFT Amplitude |X(freq)|')
#     plt.xlim(0, BW)
#     plt.ylim(-yl,yl)

#     plt.subplot(122)
#     plt.plot(f[i], 'r')
#     plt.xlabel('Time (s)')
#     plt.ylabel('Amplitude')
#     plt.tight_layout()
#     plt.show()
