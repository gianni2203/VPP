# %% Import dei moduli
import time

import nidaqmx
import matplotlib.pyplot as plt
import pyvisa
import numpy as np

# Import di sotto-moduli (NON SERVE, ma ci dà i suggerimenti nell'IDE)
import nidaqmx.constants
import nidaqmx.system

# %% Stampa delle caratteristiche principali dei dispositivi DAQ collegati
system = nidaqmx.system.System.local()

for device in system.devices:
    print(f'Nome dispositivo: {device.name}')
    print(f'Modello: {device.product_type}')
    print(f'Simulato: {device.is_simulated}')
    print()

dev_name = 'Dev4'

device = system.devices[dev_name]

print(device.is_simulated)

# %% Definizione di un task per l'acquisizione di N campioni

channel1 = 'ai0'
channel2 = 'ai0'
# Frequenza di campionamento
fs = 1000
Ts = 60
N = int(Ts * fs)

# Inizializzazione dell'oggetto task
task = nidaqmx.Task()

# Aggiunta di un canale analog input al task. Altri parametri impostati:
# modalità differenziale, range di tensione atteso in ingresso
task.ai_channels.add_ai_voltage_chan(
    f"{dev_name}/{channel1}",
    terminal_config=nidaqmx.constants.TerminalConfiguration.DIFF,
    min_val=-10,
    max_val=10
)

# task.ai_channels.add_ai_voltage_chan(
#     f"{dev_name}/{channel2}",
#     terminal_config=nidaqmx.constants.TerminalConfiguration.DIFF,
#     min_val=-10,
#     max_val=10
# )

# task.ai_channels.add_ai_voltage_chan(
#     f"{dev_name}/ai2",
#     terminal_config=nidaqmx.constants.TerminalConfiguration.DIFF,
#     min_val=-10,
#     max_val=10
# )

# task.timing.cfg_samp_clk_timing(
#     fs, sample_mode=nidaqmx.constants.AcquisitionType.FINITE,
#     samps_per_chan=N
# )

# Metodo start: porta il task in stato running (in questo caso è opzionale)
task.start()


# Trasferimento degli N campioni acquisiti con la scheda DAQ
x = task.read(N, timeout=Ts + 10)

# Chiusura del task
task.close()

#%%
n = np.arange(N)
t = n / fs

# Plot dei campioni
plt.figure()
# plt.subplot(311)
plt.plot(t, x)
plt.show()

np.save(f"data/video_scarpa2", x)

# %%
data = np.load("data/video_scarpa.npy")

plt.plot(t, data)