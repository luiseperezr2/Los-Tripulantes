from adquisicion import leer_datos_serial
from analisis import AnalizadorFFT
from visualizacion import graficar_senal_y_fft

PUERTO = 'COM3'
BAUDRATE = 115200
NUM_MUESTRAS = 1024
FS = 1000  # Frecuencia de muestreo

# 1. Leer señal desde el puerto serial
senal = leer_datos_serial(PUERTO, BAUDRATE, NUM_MUESTRAS)

# 2. Crear analizador FFT
analizador = AnalizadorFFT(senal, FS)

# 3. Calcular FFT (puedes elegir ventana: "hann", "hamming", "blackman", "rectangular")
frecuencias, X, magnitudes, fases = analizador.fft(ventana="hann")

# 4. Graficar señal y espectro
graficar_senal_y_fft(senal, frecuencias, magnitudes)