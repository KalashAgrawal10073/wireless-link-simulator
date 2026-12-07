import numpy as np, matplotlib.pyplot as plt          # numpy handles the arrays, and matplotlib for graphs
from scipy.special import erfc                        # erfc is a math function

N = 10**6                                             # 1,000,000 bits, a large number is required to actually see the error
bits = np.random.randint(0, 2, N)                     # makes a million random 0s and 1s, this is the message being sent (1D NumPy array of N random binary integers (0 or 1))
symbols = 2*bits - 1                                  # 0 -> -1, 1 -> +1 (BPSK)

ebn0_db = np.arange(0, 9)                             # signal quality levels (dB unit)
ber = []                                              # empty list that will hold one error rate per level
for s in ebn0_db:
    ebn0 = 10**(s/10)                                 # Eb/N0 as a ratio (converts dB into a plain ratio)
    sigma = np.sqrt(1/(2*ebn0))                       # noise standard deviation, sigma = sqrt(1/2(ebn0)), here ebn0 is treated as a ratio, and Eb individually is taken as 1, decides how big the noise should be for this level
    rx = symbols + sigma*np.random.randn(N)           # this is the channel, randn gives random numbers from a bell curve, multiplying by sigma sets the noise size, and adding it to symbols is what a noisy channel does. This is called AWGN (additive white Gaussian noise), rx is what the receiver actually sees after the channel
    ber.append(np.mean((rx > 0) != bits))          

theory = 0.5*erfc(np.sqrt(10**(ebn0_db/10)))          # textbook BPSK error rate
plt.semilogy(ebn0_db, ber, 'o', label='simulated')    
plt.semilogy(ebn0_db, theory, '-', label='theory')    # plots ber and theory data on a log-scale y-axis
plt.xlabel('Eb/N0 (dB)'); plt.ylabel('BER'); plt.legend(); plt.grid(True) # labels x and y axis, puts a legend, puts a grid
plt.savefig('ber_bpsk.png')

print("bit  symbol   rx      decision")
for i in range(10):
    print(bits[i], "  ", symbols[i], "  ", round(rx[i], 3), "  ", int(rx[i] > 0))

plt.show()
