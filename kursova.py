import math
import tkinter as tk
from tkinter import messagebox, filedialog

try:
    import matplotlib.pyplot as plt
    GRAPH = True
except:
    GRAPH = False

C = 3e8

def db(x):
    return f"{x:.2f} дБ"

def dbm(x):
    return f"{x:.2f} дБм"

def dbm_to_watt(x):
    return 10 ** ((x - 30) / 10)

def free_space_loss(d, f):
    return 32.44 + 20 * math.log10(d) + 20 * math.log10(f)

def wave_length(f):
    return C / (f * 1e6)

def thermal_noise(b, nf):
    return -174 + 10 * math.log10(b * 1e6) + nf

def antenna_gain(d, f, e):
    wave = wave_length(f)
    gain = (e / 100) * (math.pi * d / wave) ** 2
    return 10 * math.log10(gain)

def quality_text(m):
    if m >= 20:
        return "зв'язок дуже надійний"
    if m >= 10:
        return "зв'язок нормальний"
    if m >= 0:
        return "зв'язок можливий, але запас малий"
    return "зв'язок нестабільний або неможливий"

class App:

    def __init__(self, root):

        self.root = root
        root.title("Калькулятор енергетичного бюджету")
        root.geometry("900x650")

        self.entries = {}
        self.ant = {}

        self.make_ui()

    def make_ui(self):

        main = tk.Frame(self.root, padx=10, pady=10)
        main.pack(fill="both", expand=True)

        left = tk.Frame(main)
        left.pack(side="left", fill="y")

        right = tk.Frame(main)
        right.pack(side="right", fill="both", expand=True)

        tk.Label(
            left,
            text="Параметри радіолінії",
            font=("Arial", 14, "bold")
        ).pack(pady=5)

        fields = [
            ("distance", "Відстань", "5"),
            ("frequency", "Частота", "2400"),
            ("tx_power", "Tx потужність", "20"),
            ("tx_gain", "Tx підсилення", "14"),
            ("rx_gain", "Rx підсилення", "14"),
            ("tx_loss", "Tx втрати", "1.5"),
            ("rx_loss", "Rx втрати", "1.5"),
            ("extra_loss", "Додаткові", "4"),
            ("sensitivity", "Чутливість", "-82"),
            ("bandwidth", "Смуга", "20"),
            ("noise_figure", "Шум", "6")
        ]

        for key, text, value in fields:

            row = tk.Frame(left)
            row.pack(anchor="w", pady=2)

            tk.Label(row, text=text, width=18, anchor="w").pack(side="left")

            e = tk.Entry(row, width=12)
            e.insert(0, value)
            e.pack(side="left")

            self.entries[key] = e

        box = tk.Frame(left, pady=10)
        box.pack(fill="x")

        buttons = [
            ("Розрахувати", self.calculate),
            ("Графік", self.show_graph),
            ("Зберегти", self.save_report),
            ("Формули", self.show_formulas),
            ("Приклад", self.load_example),
            ("Очистити", self.clear_output)
        ]

        for text, cmd in buttons:
            tk.Button(box, text=text, command=cmd).pack(fill="x", pady=1)

        frame = tk.LabelFrame(left, text="Антена", padx=5, pady=5)
        frame.pack(fill="x", pady=10)

        antenna = [
            ("diameter", "Діаметр", "0.6"),
            ("frequency", "Частота", "2400"),
            ("efficiency", "ККД", "60")
        ]

        for key, text, value in antenna:

            row = tk.Frame(frame)
            row.pack(anchor="w")

            tk.Label(row, text=text, width=15, anchor="w").pack(side="left")

            e = tk.Entry(row, width=10)
            e.insert(0, value)
            e.pack(side="left")

            self.ant[key] = e

        tk.Button(
            frame,
            text="Розрахувати антену",
            command=self.calculate_antenna
        ).pack(pady=5)

        self.output = tk.Text(right, font=("Consolas", 11))
        self.output.pack(fill="both", expand=True)

    def read(self, entry, name):

        try:
            return float(entry.get().replace(",", "."))
        except:
            raise ValueError(f"Помилка у полі: {name}")

    def get_data(self):

        return {
            key: self.read(entry, key)
            for key, entry in self.entries.items()
        }

    def calculate_budget(self, d):

        loss = free_space_loss(d["distance"], d["frequency"])

        eirp = d["tx_power"] + d["tx_gain"] - d["tx_loss"]

        rx = eirp + d["rx_gain"] - loss - d["rx_loss"] - d["extra_loss"]

        noise = thermal_noise(d["bandwidth"], d["noise_figure"])

        margin = rx - d["sensitivity"]

        return {
            "loss": loss,
            "eirp": eirp,
            "rx": rx,
            "noise": noise,
            "snr": rx - noise,
            "margin": margin,
            "wave": wave_length(d["frequency"])
        }

    def make_report(self, d, r):

        return f"""
ВХІДНІ ДАНІ
-----------------------------------
Відстань:      {d['distance']} км
Частота:       {d['frequency']} МГц
Tx потужність: {dbm(d['tx_power'])}
Tx підсилення: {db(d['tx_gain'])}
Rx підсилення: {db(d['rx_gain'])}

РЕЗУЛЬТАТИ
-----------------------------------
Довжина хвилі: {r['wave']:.4f} м
Втрати:        {db(r['loss'])}
EIRP:          {dbm(r['eirp'])}
Rx потужність: {dbm(r['rx'])}
Шум:           {dbm(r['noise'])}
SNR:           {db(r['snr'])}
Запас:         {db(r['margin'])}

Tx у ватах:    {dbm_to_watt(d['tx_power']):.6f} Вт
Rx у ватах:    {dbm_to_watt(r['rx']):.12f} Вт

Висновок:
{quality_text(r['margin'])}
"""

    def calculate(self):

        try:
            data = self.get_data()
            result = self.calculate_budget(data)

            self.output.delete("1.0", "end")
            self.output.insert("end", self.make_report(data, result))

        except Exception as e:
            messagebox.showerror("Помилка", str(e))

    def show_graph(self):

        if not GRAPH:
            messagebox.showerror("Помилка", "matplotlib не встановлений")
            return

        try:
            data = self.get_data()

            x = list(range(1, 21))
            y = [free_space_loss(i, data["frequency"]) for i in x]

            plt.plot(x, y, marker="o")
            plt.title("Втрати сигналу")
            plt.xlabel("Відстань")
            plt.ylabel("Втрати")
            plt.grid(True)
            plt.show()

        except Exception as e:
            messagebox.showerror("Помилка", str(e))

    def save_report(self):

        text = self.output.get("1.0", "end").strip()

        if not text:
            return

        path = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=[("Text", "*.txt")]
        )

        if path:

            with open(path, "w", encoding="utf-8") as f:
                f.write(text)

            messagebox.showinfo("Успіх", "Файл збережено")

    def calculate_antenna(self):

        try:
            d = self.read(self.ant["diameter"], "Діаметр")
            f = self.read(self.ant["frequency"], "Частота")
            e = self.read(self.ant["efficiency"], "ККД")

            gain = antenna_gain(d, f, e)

            messagebox.showinfo(
                "Результат",
                f"Підсилення: {db(gain)}"
            )

        except Exception as err:
            messagebox.showerror("Помилка", str(err))

    def show_formulas(self):

        text = """
Lfs = 32.44 + 20log(d) + 20log(f)

EIRP = Ptx + Gtx - Ltx

Prx = EIRP + Grx - Lfs - Lrx - Ladd

M = Prx - S

N = -174 + 10log(B) + NF

SNR = Prx - N
"""

        self.output.delete("1.0", "end")
        self.output.insert("end", text)

    def load_example(self):

        values = {
            "distance": "5",
            "frequency": "2400",
            "tx_power": "20",
            "tx_gain": "14",
            "rx_gain": "14",
            "tx_loss": "1.5",
            "rx_loss": "1.5",
            "extra_loss": "4",
            "sensitivity": "-82",
            "bandwidth": "20",
            "noise_figure": "6"
        }

        for key, value in values.items():

            self.entries[key].delete(0, "end")
            self.entries[key].insert(0, value)

        self.calculate()

    def clear_output(self):
        self.output.delete("1.0", "end")

root = tk.Tk()
app = App(root)
root.mainloop()