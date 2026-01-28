from netmiko import ConnectHandler
from datetime import datetime
import getpass


def run_network_audit():
    # Definición del dispositivo (Parámetros de Cisco)
    cisco_device = {
        'device_type': 'cisco_ios',
        'host': '192.168.1.1',  # Cambia por la IP de tu equipo
        'username': 'admin',
        'password': 'password123',
        'secret': 'cisco',      # Password de enable
        'port': 22,
    }

    print(f"--- Iniciando conexión con {cisco_device['host']} ---")

    try:
        # conexión SSH
        connection = ConnectHandler(**cisco_device)
        connection.enable()  # Entrar en modo enable

        # Ejecutar comandos
        print("Ejecutando comandos...")
        output = connection.send_command("show ip interface brief")
        version = connection.send_command("show version | i Version")

        # Guardar resultados con timestamp
        timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
        filename = f"audit_{cisco_device['host']}_{timestamp}.txt"

        with open(filename, "w") as file:
            file.write(f"Auditoria de Red - {timestamp}\n")
            file.write("="*30 + "\n")
            file.write(f"Software {version}\n")
            file.write("-" * 30 + "\n")
            file.write(output)

        print(f"¡Éxito! Reporte generado: {filename}")

        # Cerrar conexión
        connection.disconnect()

    except Exception as e:
        print(f"Error de conexión: {e}")


if __name__ == "__main__":
    run_network_audit()
