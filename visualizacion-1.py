import matplotlib.pyplot as plt

def graficar_senal_y_fft(senal, frecuencias, magnitudes, guardar=False, nombre_archivo="grafico.png"):
    """
    Grafica la señal original y su FFT.
    
    senal: lista de muestras
    frecuencias: eje de frecuencias (Hz)
    magnitudes: magnitudes normalizadas de la FFT
    guardar: si True, guarda la figura en un archivo
    nombre_archivo: nombre del archivo a guardar
    """

    # Validaciones
    if len(frecuencias) != len(magnitudes):
        raise ValueError("frecuencias y magnitudes deben tener la misma longitud")

    plt.figure(figsize=(12, 5))

    # -------------------------
    # Gráfico de la señal
    # -------------------------
    plt.subplot(1, 2, 1)
    plt.plot(senal, color="blue", linewidth=1.2)
    plt.title("Señal original")
    plt.xlabel("Muestra")
    plt.ylabel("Valor ADC")
    plt.grid(True, linestyle="--", alpha=0.5)

    # -------------------------
    # Gráfico del espectro
    # -------------------------
    plt.subplot(1, 2, 2)
    plt.plot(frecuencias, magnitudes, color="red", linewidth=1.2)
    plt.title("Espectro de Frecuencia (FFT)")
    plt.xlabel("Frecuencia (Hz)")
    plt.ylabel("Magnitud")
    plt.grid(True, linestyle="--", alpha=0.5)

    plt.tight_layout()

    # Guardar si se solicita
    if guardar:
        plt.savefig(nombre_archivo, dpi=300)

    plt.show()