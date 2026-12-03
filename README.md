# Wireless Link Simulator

Simulates BPSK transmission over an AWGN (additive white Gaussian noise) channel and compares the simulated bit error rate (BER) with the theoretical value.

![BER vs Eb/N0 for BPSK](ber_bpsk.png)

## How it works
1. Generate 1,000,000 random bits.
2. Map them to BPSK symbols (0 -> -1, 1 -> +1).
3. Add Gaussian noise whose size is set by Eb/N0 (0 to 8 dB).
4. Decide each bit from the sign of the received value.
5. Count the fraction of wrong bits (BER) and plot it against theory.

The simulated points match the theoretical curve. A large number of bits is needed because at 8 dB the error rate is around 1e-4.

## Run it
```
pip install numpy scipy matplotlib
python WirelessLinkSimulator.py
```

## Roadmap
- Hamming(7,4) error-correcting code
- Rayleigh fading channel
- QPSK modulation
