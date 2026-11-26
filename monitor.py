
import tkinter as tk
import serial

# Altere COM3 para a porta do seu Arduino
arduino = serial.Serial('COM4', 9600, timeout=0.1)

limite = 27.3

janela = tk.Tk()
janela.title("Monitor Termico")
janela.geometry("450x300")
janela.configure(bg="#20252e")

titulo = tk.Label(
    janela,
    text="MONITOR TERMICO",
    font=("Arial", 20, "bold"),
    fg="white",
    bg="#20252e"
)
titulo.pack(pady=20)

temperatura_label = tk.Label(
    janela,
    text="Temperatura: -- °C",
    font=("Arial", 24, "bold"),
    fg="white",
    bg="#20252e"
)
temperatura_label.pack(pady=15)

status_label = tk.Label(
    janela,
    text="Aguardando sensor...",
    font=("Arial", 20, "bold"),
    fg="white",
    bg="#20252e"
)
status_label.pack(pady=20)


def atualizar():
    try:
        while arduino.in_waiting:
            linha = arduino.readline().decode(
                'utf-8', errors='ignore'
            ).strip()

            if linha.startswith("Temperatura:"):
                valor = linha.split(":")[1].replace("C", "").strip()
                temperatura = float(valor)

                temperatura_label.config(
                    text=f"Temperatura: {temperatura:.1f} °C"
                )

                if temperatura >= limite:
                    status_label.config(
                        text="CALOR DA PESTE!",
                        fg="#ff4444"
                    )
                    janela.configure(bg="#401c1c")
                else:
                    status_label.config(
                        text="Temperatura ideal",
                        fg="#36d98b"
                    )
                    janela.configure(bg="#20252e")

    except (ValueError, serial.SerialException):
        pass

    janela.after(200, atualizar)


def fechar():
    if arduino.is_open:
        arduino.close()
    janela.destroy()


janela.protocol("WM_DELETE_WINDOW", fechar)

atualizar()
janela.mainloop()
