import serial

def leer_datos_serial(puerto='COM3', baudrate=115200, num_muestras=1024, timeout=1):
    datos = []

    try:
        ser = serial.Serial(puerto, baudrate, timeout=timeout)
    except serial.SerialException as e:
        print(f"Error al abrir el puerto {puerto}: {e}")
        return []

    print("Leyendo datos...")

    with ser:
        while len(datos) < num_muestras:
            try:
                linea = ser.readline().decode('utf-8').strip()

                # Ignorar líneas vacías
                if not linea:
                    continue

                # Caso 1: número entero o flotante
                try:
                    valor = float(linea)
                    datos.append(valor)
                    continue
                except ValueError:
                    pass

                # Caso 2: lista tipo [1,2,3]
                if linea.startswith("[") and linea.endswith("]"):
                    try:
                        valores = linea[1:-1].split(",")
                        for v in valores:
                            datos.append(float(v.strip()))
                            if len(datos) >= num_muestras:
                                break
                        continue
                    except:
                        pass

                # Si llega ruido, lo ignoramos
                # print(f"Ruido ignorado: {linea}")

            except UnicodeDecodeError:
                continue
            except Exception as e:
                print(f"Error inesperado: {e}")
                continue

    return datos