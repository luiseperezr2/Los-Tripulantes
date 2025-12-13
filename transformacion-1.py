import math
import cmath

class AnalizadorFFT:
    def __init__(self, señal: list[float], fs: float):
        """
        señal: lista de muestras reales
        fs: frecuencia de muestreo en Hz
        """
        self.señal_original = señal[:]      # Copia segura
        self.señal = señal[:]               # Señal que puede modificarse
        self.N = len(señal)
        self.fs = fs
        self.transformada: list[complex] | None = None

        # Verificar potencia de 2
        if not self._es_potencia_de_2(self.N):
            raise ValueError("La longitud de la señal debe ser potencia de 2 para la FFT recursiva.")

    # ---------------------------------------------------------
    #  Utilidades internas
    # ---------------------------------------------------------
    def _es_potencia_de_2(self, n: int) -> bool:
        return (n & (n - 1) == 0) and n != 0

    # ---------------------------------------------------------
    #  Ventanas
    # ---------------------------------------------------------
    def ventana_rectangular(self):
        return [1.0] * self.N

    def ventana_hann(self):
        return [0.5 - 0.5 * math.cos(2 * math.pi * n / (self.N - 1)) for n in range(self.N)]

    def ventana_hamming(self):
        return [0.54 - 0.46 * math.cos(2 * math.pi * n / (self.N - 1)) for n in range(self.N)]

    def ventana_blackman(self):
        return [
            0.42 - 0.5 * math.cos(2 * math.pi * n / (self.N - 1)) +
            0.08 * math.cos(4 * math.pi * n / (self.N - 1))
            for n in range(self.N)
        ]

    def aplicar_ventana(self, tipo="hann"):
        ventanas = {
            "rectangular": self.ventana_rectangular,
            "hann": self.ventana_hann,
            "hamming": self.ventana_hamming,
            "blackman": self.ventana_blackman
        }

        if tipo not in ventanas:
            raise ValueError(f"Ventana '{tipo}' no reconocida.")

        w = ventanas[tipo]()
        self.señal = [self.señal_original[i] * w[i] for i in range(self.N)]

    # ---------------------------------------------------------
    #  FFT recursiva (Cooley–Tukey)
    # ---------------------------------------------------------
    def _fft(self, x: list[complex]) -> list[complex]:
        n = len(x)
        if n <= 1:
            return x
        even = self._fft(x[0::2])
        odd = self._fft(x[1::2])
        T = [cmath.exp(-2j * math.pi * k / n) * odd[k] for k in range(n // 2)]
        return [even[k] + T[k] for k in range(n // 2)] + \
               [even[k] - T[k] for k in range(n // 2)]

    # ---------------------------------------------------------
    #  FFT completa
    # ---------------------------------------------------------
    def fft(self, ventana: str | None = None):
        """
        Calcula la FFT y devuelve:
        - frecuencias (solo espectro positivo)
        - valores complejos
        - magnitudes normalizadas
        - fases
        """

        # Restaurar señal original antes de aplicar ventana
        self.señal = self.señal_original[:]

        if ventana:
            self.aplicar_ventana(ventana)

        # Convertir a complejos
        señal_c = [complex(x, 0) for x in self.señal]

        # FFT
        X = self._fft(señal_c)
        self.transformada = X

        # Solo espectro positivo
        mitad = self.N // 2
        X_pos = X[:mitad]

        # Frecuencias reales
        frecuencias = [(k * self.fs) / self.N for k in range(mitad)]

        # Magnitudes normalizadas
        magnitudes = [(2 / self.N) * abs(z) for z in X_pos]

        # Fases
        fases = [cmath.phase(z) for z in X_pos]

        return frecuencias, X_pos, magnitudes, fases

    # ---------------------------------------------------------
    #  Métodos auxiliares
    # ---------------------------------------------------------
    def obtener_magnitudes(self):
        if self.transformada is None:
            raise ValueError("Primero debes calcular la FFT.")
        mitad = self.N // 2
        return [(2 / self.N) * abs(z) for z in self.transformada[:mitad]]

    def obtener_fases(self):
        if self.transformada is None:
            raise ValueError("Primero debes calcular la FFT.")
        mitad = self.N // 2
        return [cmath.phase(z) for z in self.transformada[:mitad]]

    def frecuencia_dominante(self):
        """
        Devuelve la frecuencia con mayor magnitud.
        """
        if self.transformada is None:
            raise ValueError("Primero debes calcular la FFT.")

        magnitudes = self.obtener_magnitudes()
        idx = magnitudes.index(max(magnitudes))
        frecuencia = idx * self.fs / self.N
        return frecuencia, magnitudes[idx]