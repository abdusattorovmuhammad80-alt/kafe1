"""
Kafe kassasi: iPhone (iOS) uslubidagi zamonaviy interfeys,
yuqori va pastki tabiat foni hamda chapdan o'ngga suzuvchi taomlar karuseli.
Ishga tushirish: py kafe.py
"""

import tkinter as tk
from tkinter import messagebox, filedialog
from datetime import datetime
from pathlib import Path

RASMLAR = Path(__file__).resolve().parent / "rasmlar"

# ---------- SOZLAMALAR ----------
KAFE_NOMI = "OSHXONA KAFE"
MANZIL = "Toshkent sh., Amir Temur ko'chasi 1"
STIR = "123456789"
QQS_FOIZ = 12
XIZMAT_FOIZ = 10

MENYU = {
    "osh":      {"narx": 45000, "birlik": "porsiya", "max": 10},
    "lagman":   {"narx": 38000, "birlik": "porsiya", "max": 10},
    "manti":    {"narx": 35000, "birlik": "porsiya", "max": 8},
    "shashlik": {"narx": 22000, "birlik": "dona",    "max": 20},
    "somsa":    {"narx": 12000, "birlik": "dona",    "max": 20},
    "salat":    {"narx": 18000, "birlik": "porsiya", "max": 6},
    "non":      {"narx": 4000,  "birlik": "dona",    "max": 10},
    "choy":     {"narx": 8000,  "birlik": "choynak", "max": 5},
    "kofe":     {"narx": 20000, "birlik": "stakan",  "max": 5},
    "kola":     {"narx": 10000, "birlik": "dona",    "max": 6},
}

RAQAM_FAYLI = Path(__file__).resolve().parent / "buyurtma_raqami.txt"


def keyingi_raqam():
    try:
        return int(RAQAM_FAYLI.read_text()) + 1
    except (FileNotFoundError, ValueError):
        return 1


# ---------- HISOB-KITOB ----------
def som(summa):
    return f"{summa:,}".replace(",", " ") + " so'm"


def hisobla(buyurtma):
    taomlar = sum(MENYU[nom]["narx"] * soni for nom, soni in buyurtma.items())
    xizmat = round(taomlar * XIZMAT_FOIZ / 100)
    jami = taomlar + xizmat
    qqs = round(jami * QQS_FOIZ / (100 + QQS_FOIZ))
    return {
        "taomlar": taomlar,
        "xizmat": xizmat,
        "jami": jami,
        "qqs": qqs,
        "qqssiz": jami - qqs,
    }


def chek_matni(buyurtma, h, tolov, raqam, berilgan=0):
    keng = 48
    chiziq = "-" * keng
    q = [
        "=" * keng,
        KAFE_NOMI.center(keng),
        MANZIL.center(keng),
        f"STIR: {STIR}".center(keng),
        "=" * keng,
    ]
    hozir = datetime.now()
    q += [
        f"Buyurtma raqami: {raqam:03d}",
        f"Sana: {hozir:%d.%m.%Y %H:%M}",
        chiziq,
        f"{'Nomi':<11}{'Soni':<13}{'Narxi':>11}{'Summa':>13}",
        chiziq,
    ]
    for nom, soni in buyurtma.items():
        narx = MENYU[nom]["narx"]
        miqdor = f"{soni} {MENYU[nom]['birlik']}"
        narx_m = f"{narx:,}".replace(",", " ")
        summa_m = f"{narx * soni:,}".replace(",", " ")
        q.append(f"{nom.title():<11}{miqdor:<13}{narx_m:>11}{summa_m:>13}")

    def qator(nom, summa):
        return f"{nom:<28}{som(summa):>20}"

    q += [
        chiziq,
        qator("Taomlar summasi:", h["taomlar"]),
        qator(f"Xizmat haqi ({XIZMAT_FOIZ}%):", h["xizmat"]),
        chiziq,
        qator("JAMI TO'LOV:", h["jami"]),
        chiziq,
        qator("QQS siz summa:", h["qqssiz"]),
        qator(f"Shundan QQS ({QQS_FOIZ}%):", h["qqs"]),
        chiziq,
        f"To'lov turi: {tolov}",
    ]
    if tolov == "Naqd":
        q += [qator("Berildi:", berilgan), qator("Qaytim:", berilgan - h["jami"])]
    q += [
        "=" * keng,
        "Xaridingiz uchun rahmat!".center(keng),
        "Yana kutib qolamiz :)".center(keng),
        "(Namuna chek, fiskal chek emas)".center(keng),
        "=" * keng,
    ]
    return "\n".join(q)


# ---------- iOS & TABIAT DIZAYN PALITRASI ----------
FON_ASOSIY = "#F2F4F7"      # iOS System Gray 6
KARTA_OQ = "#FFFFFF"
KARTA_BORDER = "#E5E7EB"
IOS_BLUE = "#007AFF"        # iPhone asosiy ko'k aksenti
IOS_GREEN = "#34C759"       # iPhone yashil aksenti
IOS_RED = "#FF3B30"         # iPhone qizil aksenti
IOS_GRAY = "#8E8E93"        # iPhone ikkilamchi matn
IOS_DARK = "#1C1C1E"        # iPhone asosiy matn
IOS_PILL = "#F2F2F7"
F = "Segoe UI"


def rasm_yukla(nom, max_olcham=110):
    """rasmlar/<nom>.png ni o'qiydi va kerakli o'lchamga kichraytiradi."""
    yol = RASMLAR / f"{nom}.png"
    if not yol.exists():
        return None
    try:
        r = tk.PhotoImage(file=str(yol))
    except tk.TclError:
        return None
    k = -(-max(r.width(), r.height()) // max_olcham)
    return r.subsample(k) if k > 1 else r


def yumaloq_tortburchak(canvas, x1, y1, x2, y2, r=18, **kwargs):
    """Canvas ichida iPhone uslubidagi yumaloq burchakli shakl chizadi."""
    nuqtalar = [
        x1 + r, y1,
        x2 - r, y1,
        x2, y1,
        x2, y1 + r,
        x2, y2 - r,
        x2, y2,
        x2 - r, y2,
        x1 + r, y2,
        x1, y2,
        x1, y2 - r,
        x1, y1 + r,
        x1, y1,
    ]
    return canvas.create_polygon(nuqtalar, smooth=True, **kwargs)


class IPhoneButton(tk.Canvas):
    """iOS uslubidagi yumaloq burchakli interaktiv tugma."""

    def __init__(self, parent, text, command, bg=IOS_BLUE, fg="#FFFFFF",
                 hover_bg=None, height=40, radius=12, font_size=11, width=None):
        super().__init__(
            parent,
            height=height,
            bg=parent["bg"],
            highlightthickness=0,
            bd=0,
            cursor="hand2",
        )
        if width:
            self.configure(width=width)
        self.text = text
        self.command = command
        self.default_bg = bg
        self.hover_bg = hover_bg or self._darken(bg)
        self.current_bg = bg
        self.fg = fg
        self.radius = radius
        self.font = (F, font_size, "bold")

        self.bind("<Configure>", lambda e: self._draw())
        self.bind("<Enter>", self._on_enter)
        self.bind("<Leave>", self._on_leave)
        self.bind("<Button-1>", self._on_click)

    @staticmethod
    def _darken(hex_color):
        hex_color = hex_color.lstrip("#")
        rgb = [max(0, int(hex_color[i:i + 2], 16) - 22) for i in (0, 2, 4)]
        return f"#{rgb[0]:02x}{rgb[1]:02x}{rgb[2]:02x}"

    def _draw(self):
        self.delete("all")
        w = max(self.winfo_width(), 20)
        h = max(self.winfo_height(), 20)
        yumaloq_tortburchak(
            self, 1, 1, w - 1, h - 1, r=self.radius,
            fill=self.current_bg, outline=""
        )
        self.create_text(
            w // 2, h // 2, text=self.text, fill=self.fg, font=self.font
        )

    def _on_enter(self, _):
        self.current_bg = self.hover_bg
        self._draw()

    def _on_leave(self, _):
        self.current_bg = self.default_bg
        self._draw()

    def _on_click(self, _):
        if self.command:
            self.command()


class Kassa(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title(f"{KAFE_NOMI} — iOS POS")
        self.geometry("1340x860")
        self.minsize(1240, 780)
        self.configure(bg=FON_ASOSIY)

        self.buyurtma = {}
        self.sonlar = {}
        self.kartalar = {}
        self.rasmlar = {}
        self.karusel_rasmlar = {}
        self.kichik = {}
        self.karusel_pauza = False
        self.karusel_elementlar = []

        self.tolov = tk.StringVar(value="Naqd")
        self.berilgan = tk.StringVar()
        self.berilgan.trace_add("write", lambda *_: self.qaytim_yangila())

        self._rasmlarni_tayyorla()
        self._yuqori_tabiat_va_karusel_qur()
        self._asosiy_interfeys_qur()
        self._pastki_tabiat_qur()

        self.yangila()
        self._karusel_harakati()

    def _rasmlarni_tayyorla(self):
        for nom in MENYU:
            self.rasmlar[nom] = rasm_yukla(nom, max_olcham=105)
            self.karusel_rasmlar[nom] = rasm_yukla(nom, max_olcham=54)
            self.kichik[nom] = rasm_yukla(nom, max_olcham=44)

    # ---------- YUQORI TABIAT VA CHAP-O'NG KARUSEL ----------
    def _yuqori_tabiat_va_karusel_qur(self):
        self.top_canvas = tk.Canvas(
            self, height=138, bg="#D8F3DC", highlightthickness=0, bd=0
        )
        self.top_canvas.pack(fill="x", side="top")
        self.top_canvas.bind("<Configure>", lambda e: self._yuqori_fon_chiz())
        self.top_canvas.bind("<Enter>", lambda e: setattr(self, "karusel_pauza", True))
        self.top_canvas.bind("<Leave>", lambda e: setattr(self, "karusel_pauza", False))

        # Karusel kartochkalari (chapdan o'ngga yuruvchi)
        qadam = 235
        for idx, (nom, info) in enumerate(MENYU.items()):
            x = idx * qadam
            self.karusel_elementlar.append({
                "nom": nom,
                "narx": som(info["narx"]),
                "x": float(x),
                "w": 215,
            })

    def _yuqori_fon_chiz(self):
        c = self.top_canvas
        c.delete("fon")
        w = max(c.winfo_width(), 1340)
        h = 138

        # Osmon gradient chiziqlari
        osmon_ranglar = ["#CBEBFA", "#D7F2EE", "#E6F8E9", "#F2F4F7"]
        qadam_h = h // len(osmon_ranglar)
        for i, rang in enumerate(osmon_ranglar):
            c.create_rectangle(
                0, i * qadam_h, w, (i + 1) * qadam_h + 4,
                fill=rang, outline="", tags="fon"
            )

        # Quyosh va yumshoq bulutlar
        c.create_oval(w - 130, 12, w - 64, 78, fill="#FFE66D", outline="", tags="fon")
        for bx, by in [(110, 22), (460, 16), (860, 24)]:
            c.create_oval(bx, by, bx + 54, by + 24, fill="#FFFFFF", outline="", tags="fon")
            c.create_oval(bx + 20, by - 8, bx + 78, by + 22, fill="#FFFFFF", outline="", tags="fon")

        # Uzoq va yaqin yashil tog'lar / tepaliklar (tabiat foni)
        c.create_polygon(
            0, h, 0, 82, 180, 46, 390, 88, 620, 42, 880, 84, 1140, 48, w, 78, w, h,
            smooth=True, fill="#95D5B2", outline="", tags="fon"
        )
        c.create_polygon(
            0, h, 0, 98, 250, 72, 520, 102, 790, 68, 1080, 96, w, 74, w, h,
            smooth=True, fill="#74C69D", outline="", tags="fon"
        )

        # Kichik daraxt siluetlari
        for tx in range(45, w, 190):
            c.create_rectangle(tx - 2, 78, tx + 2, 95, fill="#5C4033", outline="", tags="fon")
            c.create_oval(tx - 12, 56, tx + 12, 82, fill="#40916C", outline="", tags="fon")

        # iPhone Dynamic Island uslubidagi yuqori sarlavha kapsulasi
        island_w = 340
        ix1 = (w - island_w) // 2
        ix2 = ix1 + island_w
        yumaloq_tortburchak(c, ix1, 8, ix2, 42, r=18, fill="#1C1C1E", outline="", tags="fon")
        c.create_oval(ix1 + 16, 19, ix1 + 28, 31, fill=IOS_GREEN, outline="", tags="fon")
        c.create_text(
            w // 2 + 8, 25,
            text=f"{KAFE_NOMI}  •  JONLI MENYU",
            fill="#FFFFFF",
            font=(F, 10, "bold"),
            tags="fon",
        )
        c.tag_lower("fon")

    def _karusel_harakati(self):
        c = self.top_canvas
        w = max(c.winfo_width(), 1340)
        qadam = 235
        umumiy_kenglik = len(self.karusel_elementlar) * qadam

        if not self.karusel_pauza:
            for el in self.karusel_elementlar:
                el["x"] += 1.4  # Chapdan o'ngga harakat
                if el["x"] > w + 20:
                    el["x"] -= umumiy_kenglik

        c.delete("karusel")
        for el in self.karusel_elementlar:
            x1 = int(el["x"])
            y1 = 52
            x2 = x1 + el["w"]
            y2 = 126
            if x2 < -30 or x1 > w + 30:
                continue

            tag = f"item_{el['nom']}"
            # Yumshoq soya va iPhone kartochka
            yumaloq_tortburchak(
                c, x1 + 2, y1 + 3, x2 + 2, y2 + 3, r=18,
                fill="#52B788", outline="", tags=("karusel", tag)
            )
            yumaloq_tortburchak(
                c, x1, y1, x2, y2, r=18,
                fill="#FFFFFF", outline="#E5E7EB", tags=("karusel", tag)
            )

            img = self.karusel_rasmlar.get(el["nom"])
            if img:
                c.create_image(x1 + 36, (y1 + y2) // 2, image=img, tags=("karusel", tag))

            c.create_text(
                x1 + 74, y1 + 24,
                text=el["nom"].title(),
                anchor="w",
                fill=IOS_DARK,
                font=(F, 11, "bold"),
                tags=("karusel", tag),
            )
            c.create_text(
                x1 + 74, y1 + 48,
                text=el["narx"],
                anchor="w",
                fill=IOS_BLUE,
                font=(F, 10, "bold"),
                tags=("karusel", tag),
            )
            c.tag_bind(tag, "<Button-1>", lambda e, n=el["nom"]: self.ozgartir(n, 1))

        self.after(24, self._karusel_harakati)

    # ---------- PASTKI TABIAT PANELI ----------
    def _pastki_tabiat_qur(self):
        self.bottom_canvas = tk.Canvas(
            self, height=44, bg=FON_ASOSIY, highlightthickness=0, bd=0
        )
        self.bottom_canvas.pack(fill="x", side="bottom")
        self.bottom_canvas.bind("<Configure>", lambda e: self._pastki_fon_chiz())

    def _pastki_fon_chiz(self):
        c = self.bottom_canvas
        c.delete("all")
        w = max(c.winfo_width(), 1340)
        h = 44

        # Yam-yashil o'tloq va tabiat chizig'i
        c.create_polygon(
            0, h, 0, 22, 220, 10, 480, 24, 760, 12, 1060, 22, w, 10, w, h,
            smooth=True, fill="#74C69D", outline=""
        )
        c.create_polygon(
            0, h, 0, 28, 300, 18, 640, 28, 980, 16, w, 24, w, h,
            smooth=True, fill="#40916C", outline=""
        )
        # Mayda gullar va barglar
        for gx in range(35, w, 140):
            c.create_oval(gx, 16, gx + 7, 23, fill="#FFD166", outline="")
            c.create_oval(gx + 55, 20, gx + 61, 26, fill="#FFFFFF", outline="")

        c.create_text(
            w // 2, 28,
            text=f"🌿 {MANZIL}  •  QQS ({QQS_FOIZ}%) narxlarga kiritilgan",
            fill="#FFFFFF",
            font=(F, 9, "bold"),
        )

    # ---------- ASOSIY iPHONE USLUBIDAGI MENYU VA KASSA ----------
    def _asosiy_interfeys_qur(self):
        asos = tk.Frame(self, bg=FON_ASOSIY, padx=16, pady=10)
        asos.pack(fill="both", expand=True)

        # Chap panel: 5 ustunli (2 qator) iPhone kartochkalar tarmog'i
        chap = tk.Frame(asos, bg=FON_ASOSIY)
        chap.pack(side="left", fill="both", expand=True, padx=(0, 14))

        ustunlar_soni = 5
        for c in range(ustunlar_soni):
            chap.columnconfigure(c, weight=1, uniform="ios_col")
        for r in range(2):
            chap.rowconfigure(r, weight=1, uniform="ios_row")

        for i, (nom, m) in enumerate(MENYU.items()):
            karta = tk.Frame(
                chap,
                bg=KARTA_OQ,
                padx=10,
                pady=10,
                highlightthickness=2,
                highlightbackground=KARTA_BORDER,
                highlightcolor=IOS_BLUE,
            )
            karta.grid(
                row=i // ustunlar_soni,
                column=i % ustunlar_soni,
                padx=6,
                pady=6,
                sticky="nsew",
            )
            self.kartalar[nom] = karta

            r = self.rasmlar.get(nom)
            if r:
                img_lbl = tk.Label(karta, image=r, bg=KARTA_OQ, bd=0, cursor="hand2")
                img_lbl.pack(pady=(2, 4))
                img_lbl.bind("<Button-1>", lambda e, n=nom: self.ozgartir(n, 1))

            tk.Label(
                karta, text=nom.title(), bg=KARTA_OQ, fg=IOS_DARK,
                font=(F, 12, "bold")
            ).pack()

            tk.Label(
                karta, text=som(m["narx"]), bg=KARTA_OQ, fg=IOS_BLUE,
                font=(F, 11, "bold")
            ).pack(pady=(1, 0))

            tk.Label(
                karta, text=f"{m['birlik']} • max {m['max']}",
                bg=KARTA_OQ, fg=IOS_GRAY, font=(F, 8)
            ).pack(pady=(0, 6))

            # iOS Steppers (-  0  +)
            stepper = tk.Frame(karta, bg=IOS_PILL, padx=4, pady=3)
            stepper.pack(side="bottom", fill="x")

            btn_minus = tk.Label(
                stepper, text="−", bg=KARTA_OQ, fg=IOS_DARK,
                font=(F, 12, "bold"), width=3, cursor="hand2", pady=2
            )
            btn_minus.pack(side="left")
            btn_minus.bind("<Button-1>", lambda e, n=nom: self.ozgartir(n, -1))

            s = tk.Label(
                stepper, text="0", bg=IOS_PILL, fg=IOS_DARK,
                font=(F, 12, "bold")
            )
            s.pack(side="left", expand=True, fill="x")
            self.sonlar[nom] = s

            btn_plus = tk.Label(
                stepper, text="+", bg=IOS_BLUE, fg="#FFFFFF",
                font=(F, 12, "bold"), width=3, cursor="hand2", pady=2
            )
            btn_plus.pack(side="right")
            btn_plus.bind("<Button-1>", lambda e, n=nom: self.ozgartir(n, 1))

        # O'ng panel: iPhone Wallet / Order Sheet uslubida buyurtma paneli
        ong = tk.Frame(
            asos, bg=KARTA_OQ, padx=18, pady=14, width=385,
            highlightthickness=1, highlightbackground=KARTA_BORDER
        )
        ong.pack(side="right", fill="y")
        ong.pack_propagate(False)

        header = tk.Frame(ong, bg=KARTA_OQ)
        header.pack(fill="x")
        tk.Label(
            header, text="Buyurtma", bg=KARTA_OQ, fg=IOS_DARK,
            font=(F, 17, "bold")
        ).pack(side="left")
        self.savat_badge = tk.Label(
            header, text="0 ta", bg=IOS_PILL, fg=IOS_BLUE,
            font=(F, 10, "bold"), padx=10, pady=3
        )
        self.savat_badge.pack(side="right")

        tk.Frame(ong, bg=KARTA_BORDER, height=1).pack(fill="x", pady=(10, 6))

        past = tk.Frame(ong, bg=KARTA_OQ)
        past.pack(side="bottom", fill="x")

        self.royxat = tk.Label(
            ong, bg=KARTA_OQ, fg=IOS_DARK, justify="left", anchor="nw",
            font=("Consolas", 10), pady=4
        )
        self.royxat.pack(fill="both", expand=True)

        # Hisob-kitob bloki
        hisob_box = tk.Frame(past, bg=IOS_PILL, padx=12, pady=10)
        hisob_box.pack(fill="x", pady=(4, 8))

        self.summalar = tk.Label(
            hisob_box, bg=IOS_PILL, fg=IOS_GRAY, justify="left",
            font=(F, 10)
        )
        self.summalar.pack(anchor="w")

        self.jami = tk.Label(
            hisob_box, bg=IOS_PILL, fg=IOS_DARK,
            font=(F, 20, "bold"), pady=2
        )
        self.jami.pack(anchor="w")

        # To'lov turi (Segmented Control ko'rinishida)
        tolov_frame = tk.Frame(past, bg=IOS_PILL, padx=4, pady=4)
        tolov_frame.pack(fill="x", pady=(0, 8))
        for t in ("Naqd", "Karta"):
            tk.Radiobutton(
                tolov_frame, text=t, value=t, variable=self.tolov,
                bg=IOS_PILL, fg=IOS_DARK, selectcolor=KARTA_OQ,
                activebackground=IOS_PILL, indicatoron=False,
                font=(F, 10, "bold"), pady=5, bd=0, cursor="hand2",
                command=self.qaytim_yangila
            ).pack(side="left", expand=True, fill="x", padx=2)

        tk.Label(
            past, text="Mijoz bergan summa (so'm):",
            bg=KARTA_OQ, fg=IOS_GRAY, font=(F, 9, "bold")
        ).pack(anchor="w")

        self.kiritish = tk.Entry(
            past, textvariable=self.berilgan, font=(F, 13, "bold"),
            bg=IOS_PILL, fg=IOS_DARK, insertbackground=IOS_BLUE,
            relief="flat", bd=6
        )
        self.kiritish.pack(fill="x", pady=(3, 2))

        self.qaytim = tk.Label(past, bg=KARTA_OQ, font=(F, 11, "bold"), pady=4)
        self.qaytim.pack(anchor="w")

        IPhoneButton(
            past, "Buyurtma berish", self.chek,
            bg=IOS_GREEN, height=42, radius=14, font_size=12
        ).pack(fill="x", pady=(2, 6))

        IPhoneButton(
            past, "Tozalash", self.tozala,
            bg=IOS_PILL, fg=IOS_RED, hover_bg="#E5E5EA",
            height=36, radius=12, font_size=10
        ).pack(fill="x")

    # ---------- LOGIKA (O'ZGARISHSIZ VA TO'LIQ SAQLANGAN) ----------
    def ozgartir(self, nom, delta):
        yangi = self.buyurtma.get(nom, 0) + delta
        if yangi > MENYU[nom]["max"]:
            messagebox.showinfo(
                "Chegara",
                f"{nom.title()}: ko'pi bilan {MENYU[nom]['max']} {MENYU[nom]['birlik']} olish mumkin.",
            )
            return
        if yangi <= 0:
            self.buyurtma.pop(nom, None)
        else:
            self.buyurtma[nom] = yangi
        self.yangila()

    def yangila(self):
        jami_soni = sum(self.buyurtma.values())
        self.savat_badge.config(text=f"{jami_soni} ta")

        for nom, s in self.sonlar.items():
            son = self.buyurtma.get(nom, 0)
            s.config(text=str(son), fg=IOS_BLUE if son > 0 else IOS_DARK)
            rang = IOS_BLUE if son > 0 else KARTA_BORDER
            self.kartalar[nom].config(highlightbackground=rang, highlightcolor=rang)

        qatorlar = [
            f"{n.title():<10} {s:>2} x {MENYU[n]['narx']:>6} = {MENYU[n]['narx'] * s:>7}"
            for n, s in self.buyurtma.items()
        ]
        self.royxat.config(
            text="\n".join(qatorlar) or "Taom tanlash uchun kartochkani\nyoki yuqoridagi lentani bosing"
        )
        h = hisobla(self.buyurtma)
        self.summalar.config(
            text=(
                f"Taomlar: {som(h['taomlar'])}   •   Xizmat ({XIZMAT_FOIZ}%): {som(h['xizmat'])}\n"
                f"Shundan QQS ({QQS_FOIZ}%): {som(h['qqs'])}"
            )
        )
        self.jami.config(text=som(h["jami"]))
        self.qaytim_yangila()

    def berilgan_son(self):
        matn = self.berilgan.get().replace(" ", "")
        return int(matn) if matn.isascii() and matn.isdigit() else None

    def qaytim_yangila(self):
        if self.tolov.get() == "Karta":
            self.kiritish.config(state="disabled")
            self.qaytim.config(text="Karta orqali to'lov tanlandi", fg=IOS_BLUE)
            return
        self.kiritish.config(state="normal")
        jami, b = hisobla(self.buyurtma)["jami"], self.berilgan_son()
        if not self.berilgan.get():
            self.qaytim.config(text="")
        elif b is None:
            self.qaytim.config(text="Faqat raqam kiriting", fg=IOS_RED)
        elif b < jami:
            self.qaytim.config(text=f"Yetmayapti: {som(jami - b)}", fg=IOS_RED)
        else:
            self.qaytim.config(text=f"Qaytim: {som(b - jami)}", fg=IOS_GREEN)

    def chek(self):
        if not self.buyurtma:
            messagebox.showwarning("Diqqat", "Buyurtma bo'sh.")
            return
        h = hisobla(self.buyurtma)
        tolov, b = self.tolov.get(), 0
        if tolov == "Naqd":
            b = self.berilgan_son()
            if b is None or b < h["jami"]:
                messagebox.showwarning("Diqqat", f"Summa kamida {som(h['jami'])} bo'lishi kerak.")
                return
        if not self.rozilik(h, tolov, b):
            return
        raqam = keyingi_raqam()
        try:
            RAQAM_FAYLI.write_text(str(raqam))
        except OSError as e:
            messagebox.showerror("Xato", f"Buyurtma raqamini saqlab bo'lmadi: {e}")
            return
        matn = chek_matni(self.buyurtma, h, tolov, raqam, b)

        oyna = tk.Toplevel(self)
        oyna.title("Chek")
        oyna.configure(bg=KARTA_OQ, padx=18, pady=18)
        oyna.protocol("WM_DELETE_WINDOW", lambda: yangi())

        tk.Label(
            oyna, text="Buyurtmangiz qabul qilindi!", bg=KARTA_OQ, fg=IOS_GRAY,
            font=(F, 11)
        ).pack()
        tk.Label(
            oyna, text=f"№ {raqam:03d}", bg=KARTA_OQ, fg=IOS_GREEN,
            font=(F, 24, "bold"), pady=4
        ).pack()

        t = tk.Text(
            oyna, width=50, height=min(matn.count("\n") + 2, 28),
            font=("Consolas", 10), bg=IOS_PILL, fg=IOS_DARK, relief="flat", bd=10
        )
        t.insert("1.0", matn)
        t.config(state="disabled")

        def saqla():
            yol = filedialog.asksaveasfilename(
                parent=oyna, defaultextension=".txt",
                initialfile="chek.txt",
                filetypes=[("Matn fayli", "*.txt")]
            )
            if yol:
                try:
                    with open(yol, "w", encoding="utf-8") as f:
                        f.write(matn)
                except OSError as e:
                    messagebox.showerror("Xato", f"Saqlab bo'lmadi: {e}", parent=oyna)

        def yangi():
            oyna.destroy()
            self.tozala()

        IPhoneButton(
            oyna, "Yangi buyurtma", yangi,
            bg=IOS_BLUE, height=40, radius=12
        ).pack(side="bottom", fill="x", pady=(6, 0))

        IPhoneButton(
            oyna, "Faylga saqlash", saqla,
            bg=IOS_PILL, fg=IOS_DARK, hover_bg="#E5E5EA", height=38, radius=12
        ).pack(side="bottom", fill="x", pady=(10, 0))

        t.pack(fill="both", expand=True)
        oyna.wait_visibility()
        oyna.grab_set()

    def rozilik(self, h, tolov, b):
        oyna = tk.Toplevel(self)
        oyna.title("Buyurtmani tasdiqlang")
        oyna.configure(bg=KARTA_OQ, padx=22, pady=18)
        oyna.resizable(False, False)
        oyna.transient(self)
        javob = tk.BooleanVar(value=False)

        def yop(rozi):
            javob.set(rozi)
            oyna.destroy()

        oyna.protocol("WM_DELETE_WINDOW", lambda: yop(False))
        tk.Label(
            oyna, text="Siz tanlaganlar", bg=KARTA_OQ, fg=IOS_DARK,
            font=(F, 15, "bold")
        ).pack(anchor="w", pady=(0, 10))

        for nom, soni in self.buyurtma.items():
            narx = MENYU[nom]["narx"]
            r = tk.Frame(oyna, bg=IOS_PILL, padx=8, pady=4)
            r.pack(fill="x", pady=2)
            tk.Label(r, image=self.kichik.get(nom) or "", bg=IOS_PILL).pack(side="left")
            tk.Label(
                r, text=f"{nom.title()}  {soni} x {som(narx)}",
                bg=IOS_PILL, fg=IOS_DARK, font=(F, 11), padx=8
            ).pack(side="left")
            tk.Label(
                r, text=som(narx * soni),
                bg=IOS_PILL, fg=IOS_DARK, font=(F, 11, "bold"), padx=6
            ).pack(side="right")

        matn = (
            f"Taomlar: {som(h['taomlar'])}\n"
            f"Xizmat haqi ({XIZMAT_FOIZ}%): {som(h['xizmat'])}\n"
            f"To'lov turi: {tolov}"
        )
        if tolov == "Naqd":
            matn += f"\nQaytim: {som(b - h['jami'])}"
        tk.Label(
            oyna, text=matn, bg=KARTA_OQ, fg=IOS_GRAY, justify="left",
            font=(F, 10), pady=8
        ).pack(anchor="w")
        tk.Label(
            oyna, text=f"Jami: {som(h['jami'])}", bg=KARTA_OQ, fg=IOS_GREEN,
            font=(F, 19, "bold")
        ).pack(anchor="w")
        tk.Label(
            oyna, text="Buyurtma berishga rozimisiz?", bg=KARTA_OQ, fg=IOS_DARK,
            font=(F, 11), pady=10
        ).pack(anchor="w")

        IPhoneButton(
            oyna, "Ha, roziman", lambda: yop(True),
            bg=IOS_GREEN, height=40, radius=12
        ).pack(fill="x", pady=(0, 6))

        IPhoneButton(
            oyna, "Yo'q, o'zgartiraman", lambda: yop(False),
            bg=IOS_PILL, fg=IOS_DARK, hover_bg="#E5E5EA", height=38, radius=12
        ).pack(fill="x")

        oyna.wait_visibility()
        oyna.grab_set()
        self.wait_window(oyna)
        return javob.get()

    def tozala(self):
        self.buyurtma.clear()
        self.tolov.set("Naqd")
        self.kiritish.config(state="normal")
        self.berilgan.set("")
        self.yangila()


if __name__ == "__main__":
    Kassa().mainloop()
