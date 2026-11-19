"""Uporabniški vmesnik za seznam opravil (po skici s table).

1. okno: "Vpiši se!"  -> vnosno polje (uporabnik) + gumb ✓
2. okno: "Uporabnik"  -> dva seznama: ZA ŠOLO in ZA SEBE
         gumb + doda novo vrstico:  [opravilo] [✓]
         gumb "Označi"  -> obkljukana opravila označi kot opravljena
         gumb "Končaj"  -> izpiše neopravljena opravila in zapre program
"""

import tkinter as tk
from tkinter import font, messagebox

ZELENA = "#2e9e6b"


class Opravilo:
    """Ena vrstica: vnosno polje za opravilo + kljukica."""

    def __init__(self, starš):
        self.okvir = tk.Frame(starš)
        self.okvir.pack(fill="x", pady=2)

        self.besedilo = tk.Entry(self.okvir, width=22)
        self.besedilo.pack(side="left", padx=(0, 5))
        self.besedilo.focus()

        self.kljukica = tk.BooleanVar()
        tk.Checkbutton(self.okvir, text="✓", variable=self.kljukica).pack(side="left")

        self.opravljeno = False

    def oznaci(self):
        if self.kljukica.get() and not self.opravljeno:
            self.opravljeno = True
            prečrtano = font.Font(self.besedilo, self.besedilo.cget("font"))
            prečrtano.configure(overstrike=True)
            self.besedilo.configure(font=prečrtano, state="disabled")

    def ime(self):
        return self.besedilo.get().strip()


class Aplikacija(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Opravila")
        self.geometry("620x420")
        self.uporabnik = ""
        self.opravila = {"ZA ŠOLO": [], "ZA SEBE": []}
        self.prijava()

    # ---------- 1. okno: Vpiši se! ----------
    def prijava(self):
        self.okvir = tk.Frame(self, padx=30, pady=30)
        self.okvir.pack(expand=True)

        tk.Label(self.okvir, text="Vpiši se!", font=("Arial", 22), fg=ZELENA).pack(pady=20)

        vrstica = tk.Frame(self.okvir)
        vrstica.pack()
        self.vnos = tk.Entry(vrstica, width=30, font=("Arial", 14))  # *input*
        self.vnos.insert(0, "uporabnik")
        self.vnos.bind("<FocusIn>", lambda e: self.vnos.select_range(0, "end"))
        self.vnos.bind("<Return>", lambda e: self.potrdi())
        self.vnos.pack(side="left", padx=5)
        tk.Button(vrstica, text="✓", font=("Arial", 14), command=self.potrdi).pack(side="left")  # *gumb*

    def potrdi(self):
        ime = self.vnos.get().strip()
        if not ime or ime == "uporabnik":
            messagebox.showwarning("Napaka", "Vpiši svoje uporabniško ime.")
            return
        self.uporabnik = ime
        self.okvir.destroy()
        self.glavno_okno()

    # ---------- 2. okno: Uporabnik ----------
    def glavno_okno(self):
        self.okvir = tk.Frame(self, padx=20, pady=15)
        self.okvir.pack(fill="both", expand=True)

        tk.Label(self.okvir, text=self.uporabnik, font=("Arial", 16), fg=ZELENA).pack(anchor="w")

        stolpci = tk.Frame(self.okvir)
        stolpci.pack(fill="both", expand=True, pady=10)

        for kategorija in self.opravila:
            stolpec = tk.Frame(stolpci, padx=15)
            stolpec.pack(side="left", fill="both", expand=True, anchor="n")

            tk.Label(stolpec, text=kategorija, font=("Arial", 14), relief="solid",
                     bd=1, padx=10, pady=5).pack()
            seznam = tk.Frame(stolpec)
            tk.Button(stolpec, text="+", width=4,
                      command=lambda k=kategorija, s=seznam: self.dodaj(k, s)).pack(pady=5)
            seznam.pack(fill="x")

        gumbi = tk.Frame(self.okvir)
        gumbi.pack(fill="x", side="bottom")
        tk.Button(gumbi, text="Označi", width=10, command=self.oznaci).pack(side="left", padx=40)
        tk.Button(gumbi, text="Končaj", width=10, command=self.koncaj).pack(side="right", padx=40)

    def dodaj(self, kategorija, seznam):
        self.opravila[kategorija].append(Opravilo(seznam))

    def oznaci(self):
        for seznam in self.opravila.values():
            for opravilo in seznam:
                opravilo.oznaci()

    def koncaj(self):
        neopravljena = []
        for kategorija, seznam in self.opravila.items():
            for opravilo in seznam:
                if not opravilo.opravljeno and opravilo.ime():
                    neopravljena.append(f"{kategorija}: {opravilo.ime()}")

        if neopravljena:
            sporočilo = "Neopravljena opravila:\n\n" + "\n".join(neopravljena)
        else:
            sporočilo = "Vsa opravila so opravljena! 🎉"
        print(sporočilo)
        messagebox.showinfo("Končaj", sporočilo)
        self.destroy()


if __name__ == "__main__":
    Aplikacija().mainloop()
