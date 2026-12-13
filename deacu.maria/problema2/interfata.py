
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from pathlib import Path

import pandas as pd

from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.backends.backend_tkagg import NavigationToolbar2Tk


# Valorile specifice temei
X = 15
Y = 5

# Coloanele necesare
REQUIRED_COLUMNS = ["Durata", "Puls", "MaxPuls", "Calorii"]


class DataVisualizationApp:

    def __init__(self, root):
        self.root = root
        self.root.title("Proiect Python - E09")
        self.root.geometry("1100x750")
        self.root.minsize(800, 600)

        self.df = None
        self.canvas = None
        self.toolbar = None

        # Titlul ferestrei
        title = ttk.Label(
            root,
            text="Vizualizarea datelor din fisierul CSV",
            font=("Arial", 18, "bold")
        )
        title.pack(pady=15)

        # Zona pentru selectarea fisierului
        file_frame = ttk.Frame(root)
        file_frame.pack(pady=10)

        self.file_label = ttk.Label(
            file_frame,
            text="Niciun fisier selectat"
        )
        self.file_label.pack(side=tk.LEFT, padx=10)

        select_button = ttk.Button(
            file_frame,
            text="Selecteaza CSV",
            command=self.select_file
        )
        select_button.pack(side=tk.LEFT)

        # Zona pentru butoanele graficelor
        buttons_frame = ttk.Frame(root)
        buttons_frame.pack(pady=15)

        self.all_button = ttk.Button(
            buttons_frame,
            text="Toate valorile",
            command=self.plot_all,
            state=tk.DISABLED
        )
        self.all_button.pack(side=tk.LEFT, padx=5)

        self.first_button = ttk.Button(
            buttons_frame,
            text="Primele 15 valori",
            command=self.plot_first,
            state=tk.DISABLED
        )
        self.first_button.pack(side=tk.LEFT, padx=5)

        self.last_button = ttk.Button(
            buttons_frame,
            text="Ultimele 5 valori",
            command=self.plot_last,
            state=tk.DISABLED
        )
        self.last_button.pack(side=tk.LEFT, padx=5)

        # Zona in care vor fi afisate graficele
        self.graph_frame = ttk.Frame(root)
        self.graph_frame.pack(
            fill=tk.BOTH,
            expand=True,
            padx=15,
            pady=10
        )

        self.status_label = ttk.Label(
            root,
            text="Selectati un fisier CSV pentru a incepe.",
            foreground="gray"
        )
        self.status_label.pack(pady=8)

    def select_file(self):
        file_path = filedialog.askopenfilename(
            title="Selectati fisierul CSV",
            filetypes=[("CSV files", "*.csv")]
        )

        if not file_path:
            return

        try:
            data = pd.read_csv(file_path)

            missing_columns = [
                column for column in REQUIRED_COLUMNS
                if column not in data.columns
            ]

            if missing_columns:
                raise ValueError(
                    "Lipsesc urmatoarele coloane: "
                    + ", ".join(missing_columns)
                )

            self.df = data

            self.file_label.config(
                text=Path(file_path).name
            )

            # Activam butoanele dupa incarcarea datelor
            self.all_button.config(state=tk.NORMAL)
            self.first_button.config(state=tk.NORMAL)
            self.last_button.config(state=tk.NORMAL)

            self.status_label.config(
                text=f"Fisier incarcat cu succes: {len(data)} inregistrari",
                foreground="green"
            )

            self.clear_graph()

        except Exception as error:
            messagebox.showerror(
                "Eroare la citirea fisierului",
                str(error)
            )

    def clear_graph(self):
        # Stergem graficul anterior
        if self.canvas is not None:
            self.canvas.get_tk_widget().destroy()
            self.canvas = None

        if self.toolbar is not None:
            self.toolbar.destroy()
            self.toolbar = None

        # Stergem celelalte elemente din zona grafica
        for widget in self.graph_frame.winfo_children():
            widget.destroy()

    def display_figure(self, figure):
        self.clear_graph()

        # Integram figura Matplotlib in fereastra Tkinter
        self.canvas = FigureCanvasTkAgg(
            figure,
            master=self.graph_frame
        )

        self.canvas.draw()

        self.canvas.get_tk_widget().pack(
            fill=tk.BOTH,
            expand=True
        )

        # Adaugam bara de instrumente Matplotlib
        self.toolbar = NavigationToolbar2Tk(
            self.canvas,
            self.graph_frame
        )
        self.toolbar.update()

    def plot_all(self):
        if self.df is None:
            return

        columns = REQUIRED_COLUMNS

        figure = Figure(
            figsize=(10, 13),
            constrained_layout=True
        )

        axes = figure.subplots(4, 1)

        for ax, column in zip(axes, columns):
            ax.plot(self.df.index + 1, self.df[column])

            ax.set_title(
                f"Toate valorile - {column}",
                pad=12
            )

            ax.set_xlabel(
                "Numarul inregistrarii",
                labelpad=8
            )

            ax.set_ylabel(column)
            ax.grid(True)

        figure.suptitle(
            "Toate valorile din fisierul CSV",
            fontsize=14
        )

        self.display_figure(figure)


    def plot_first(self):
        if self.df is None:
            return

        columns = ["Durata", "Puls", "Calorii"]
        selected_data = self.df[columns].head(X)

        figure = Figure(figsize=(10, 8))
        axes = figure.subplots(3, 1)

        for ax, column in zip(axes, columns):
            ax.plot(
                selected_data.index + 1,
                selected_data[column],
                marker="o"
            )

            ax.set_title(f"Primele {X} valori - {column}")
            ax.set_xlabel("Numarul inregistrarii")
            ax.set_ylabel(column)
            ax.grid(True)

        figure.suptitle(f"Primele {X} inregistrari")
        figure.tight_layout(rect=[0, 0, 1, 0.96])

        self.display_figure(figure)

    def plot_last(self):
        if self.df is None:
            return

        selected_data = self.df[["Durata", "Puls"]].tail(Y)

        figure = Figure(figsize=(10, 6))
        ax = figure.add_subplot(111)

        ax.plot(
            selected_data.index + 1,
            selected_data["Durata"],
            color="orange",
            marker="+",
            label="Durata"
        )

        ax.plot(
            selected_data.index + 1,
            selected_data["Puls"],
            color="green",
            marker="+",
            label="Puls"
        )

        ax.set_title(f"Ultimele {Y} valori pentru Durata si Puls")
        ax.set_xlabel("Numarul inregistrarii")
        ax.set_ylabel("Valoare")
        ax.legend()
        ax.grid(True)

        figure.tight_layout()

        self.display_figure(figure)


# Pornirea aplicatiei
if __name__ == "__main__":
    root = tk.Tk()
    app = DataVisualizationApp(root)
    root.mainloop()
