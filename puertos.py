import serial.tools.list_ports

class Puertos:
    def __init__(self):
        pass

    def puertos_disponibles(self) -> list:
        """
        Devuelve una lista de objetos ListPortInfo.
        """
        return list(serial.tools.list_ports.comports())