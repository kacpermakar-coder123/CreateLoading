import base64, datetime, json, math, os, random, re, shutil, subprocess, sys, tempfile, threading, time, traceback
import tkinter as tk
import tkinter.font
from tkinter import ttk, filedialog, messagebox, colorchooser

DATA = os.path.join(os.path.expanduser("~"), "LoadingCreate.json")
TYPES = ["Pobieranie aplikacji", "Odinstalowywanie aplikacji", "Instalacja systemu operacyjnego", "Aktualizacja",
         "Uruchamianie / zamykanie", "Fałszywy pulpit", "Niebieski ekran (BSOD)", "Ekran blokady", "Custom"]
ICONPNG = "iVBORw0KGgoAAAANSUhEUgAAAEAAAABACAYAAACqaXHeAAANjUlEQVR4nM2ba5Ac1XXHf+d298zOzM5qd6VdPcBIPATiVYinsSUsycTBwQk2LlYO1gcZg5xKcKogKfIoHislSgVwKZiyCZRElVOxy45XCQQwtjGPFRjLsjEgYZ5CCElWSWGl3Z3dnX3MdN978qFnRlohaVea2ZX+VV011dN9+57/Pffcc869RxgP2tsNLDa8vU9Zv9SO650ThbYOj/NaBBY7Vokb63E56r+qwtL1ZpTQbR3e7FmXZ3O5HVX3taZobCRrhgu7H/j0cOWeqrASORoR/hEbbOvwELGAbb5l06m+F7WpuqtA5g0N756ZCATQoxM4WRBRhgcoqMtPW/HiO2L8jWLsY10ibwBKW4d3JM09vABt6rFe7NSv/2KWBOnVgt5ggnRW1YGNUBeNpTsnBCIGTIB4Pq44aDHeCxIW7ul6dMkm2tWwShTQUe98rJUSWy23vHANXuJ7JpGe6QoD4DRCVFAEORnFB1QUQVEUwZdEBmwYOWfv2L/2qm/T3m5YtVJBKiSMFqQ08tNueX6FSWTXYouoLUaIeCAnp9BHg6pFxJhUk7jh3nX71i3+C9rUsF4q08FUHm7r8Fgvtvnm5z5nkg1rNRqxakOHGH8ihReZwNZFPFDcUE9o0s0rWm5+vp31YmnvrNi+0qfbDbpSW259ejrRlM2ItGJDjSfVxCKyCgIJTxCJ55ZVRXXMV48FCmLFT3pRNPzHPeuWPFee6rGAbecLIirFzL0mmZmOLdrJEF4EpmYDmjMBgwVH72DI/nxIGCm+EUztNENQZ0DFQx7i9o4UHW2u1AUVEJ166y9mmTC1FVwaLf83MRCBMFKa6wM23HMpmTqPt3cPsnP/CC+/m+P5N7v5sGuEVMKQqfNiLakFVK0ks54t9n2xe93VT7Ko0/f5xqs+awm9ovcVqUtn3PBAhMiR/YMaQgSaMgGZOo8F5zSy4Bz46oIZdPUX+dnr+/nuM7vZvLOfqdkEqOKq5UEEUDXq3QQ8CWB4byBuVs1CdY7JXuJCG8/3yCrWxVdrQ4Lli2bxwt2XcPu1sxkYjihGilf9nBC1RQF3Bcs763hxiTW8uNjOXt5Zp+iFakOYZBfHqmJVEcAYwTMSE+KUbMrn/mVz+eFfX0g25TFUsNWSYLCh4iWmNftyOqAGRHOhn1KYiVom070Vgan1Ab4RPK+0Arh4VfBLRIRW+eJlLTxxx3yaMgGF0FVnHFVV/GRC1MyCsh8QRCpCVAOZxg1jhJGiY9V/b+eRZ3fz6vZ+rIvVXACniggEnhBGjvmzs3z/mxdQjBxarZKqIl4UwcHBkE6ep6cKRmC46Fj9+IcIkE4a5s7MsPTKVv7mC7PxjFQICXxDaJWr5jWy8oYz+YcfvU/rlERVq4O6WN4JX+uPBhFoyQZMywYkA8PWPYP844+28UerX+PNP+QrJEA8JaxTbrv2NBaf10T/UISpgaNwQgmA2NhFLl4JUgnD9CkJNr3fx7X3vs6WnTEJ5ekA4HvCPy09Kw7pauAenHACDoYrGb3mrE93PuSmh98kX4jjFlUqZFxxZgOXnt7AYMFiqpTgpCKgjDBSGtMBv/9DntWPfYiRWHAA52ItuHHBDIaLFlOl6TopCQCInGNKKuD7v9xDV1+x4h+Up/2CcxppSPtVu8k1IaAc0o66qmxTFRK+sL8/ZMPbvUDsI0hpxOdMq6M5ExBZrSpqqQkBoVXCaPRlaxHPSmznXiwRUCZXVUknPc5oTVGIDpByPKg66BGB5kzwsVEohI7hoqtqdMqGb3fPSOVbEJPie0JDyo9XiOP/xPETUAlpswEb7r6UbMpHNVZT3xO+/dNdrH58Oy0N1TkswBENnauBllWtAaqQTflMSY9uakZTstqmD2rfq/wuD7crkV2trTluG6AKgW/o6i/y7p7BSgRXdmo+eVYDmaSHrWIfSQSscyw4p6nyzXglEIYKlvf/b4ikb6rShKqMoBEoho6d+0fikdHYZUWU807JcPbMDMPh8TsrkVUaUj5XXxATYIxUnL+P+or05EN8T6rKH1ZFgEisii+/k0M4YKScg4Rv+OqCGQwWLN5xpBd9T+gfjrj6gmbOnJ7GqWIEXCk2+N32frrzIYF3Ah0h65Rsncczb3TTnQ8xIhUVdarces0nWHRuE935IoE//o56RiiEjqZMwH3L5o5yKoyJp8H6X3+E75mqw4GqCFCFusDwwUdDPLOluzRnS46JxrH8d78+j9aGBLnBiMAfO9/me0IxcuRHLA8uP4fTW1I4pzGpJUdoe9cwnW/3kK3zKtHi8aJqR8ipkkl6PPD0TvIjtuSoxPPVudgWPPV38zl7ZpquvhBbshPeIZdfygj15CMSvuE//up8ln5qeiUnEH8rVoZ7n9gRT62TIRx2Cpk6j9d3DPAvj3+IZ4SoNCqmFMNfNDvLL1dezu3XnkbSF3oGQ3ryIX1DEX1DUbwf0B8SOeVPL5nGr1Zdzo2fnjFK+MjG/sVTr+7nP1/aQ1MmqHr0oQZ+AMSdm9aQ4MGf7WLhvEa+cPE0wkgJfKmEsPV1Hvcvm8tt155G51u9bNyaY3fPCEaEbMrnyrOm8NkLmpg3KwNwWOF3dY/wze+9Q6bOq4kTBDUiAABV6gLDXz76Dk/eMZ/5c7KEpY6XjaOqMqspybKFM1i2cMaRmkHhY8L3DUUsf+gt9g+ENKT8mow+1DAcdgrJwJAbivjSmi10vtVbWaLKhtGUQtpy/t9pfFmnRFYrmR8jBzw93xM+7Brm+jVb2Lg1x5R07YSHGucDrIsNYv9QxHXf2sx9T+zAHazKLt66NxJPDSNS+R0/IyViYhI8Izz22y6W/POr/GZbH1OzQe22yUqo+RaYdUrCFwJfuPPH23j29z3cef0cPnNuU+wllqDEUyJGvBEqUPGm3tqd54Gnd/GDl/eSTno0pKpPfhwOE7IHWNbQ1ikJNm3Lcd23NjN/TgNLr5zOwnmNzGmpoykTjIrj+4ci9uYKvPJBP4/9touX3s0xOGJpygSVaTIRmNBN0Mgq9XU+KGzeMcCm9/toSHk0ZnzOnJ6mPhlHedYp7+0dIjcY0TMY4huhvi5+bqIEL2PCd4HLvnsm6VU8t97BiI3v5ShrtBAbUN8TptUHKAcM5URjUrbBgZLFj38HnpDw/VFusSutf9EkCH0wJo2Ag1H2CU4GHBcBJ+t5sePh9JgIiJ2UeLd2kjV1bAgkPAMH5QzGg3ETYAQKkTJYCGmZEpDw4+zMhJ1wQ44pkaIKe3MFBKiv88cdK4yLACMwEiozmxLc9aVzuf6i6aSTTOxZEoWcjcb1CQWsVV7Z3s+an+zk11tz1Kf8cWnCmARIaeSnNwa8cNdlzGwSHup6itzgMGDQWmzRHgSDoBpxRmomNzYtOqZ3P3/RVD53YTNtD7zBz7d0jytuGJMAI0J+JOThm86jucly8eZ72DzwKpjE8Vmd8UAEXMiGU7/Cv8+5Je7HOMKWyMYh+P3L5vLSuzls6RDm0XCAAJGPSSMCxcjR2hjw5YtbeWTfT9g88BrJuhlYnbi6iVJGjbV7/5ebWz7LFfVnYdWNaRMCP849nDk9zeVnNPDSu71HDJ3FeAplAkJfSETe4Rotb1ImAugNB0FKmxQ1Vv1R3wQ88QAl70aOvQGBdMIceaUSQW3kQ0yAJMIoROlHTHZURzROb+/tKfKrbQN87ezPsGbXEwwUu0ECanJE47AdNNhokE81X8knM3NLKfGxzWF5pHODIa/tGCiRcEgfBcFGFqQPwKetw+xbvyTfuqLzTUxwitrQAd5BL+Abj7see4/Ouy5j0yX/yp0f/IA+LVI+nF9LCAIacUbdDO47bTlpk8Sqi43jUb8llbzD/U/tZE9vgeb6Q/OGqphANBrJQfBeTEDTGYb4vOLvjOdfU5KrAufifN4r2wb48r9tYc2fn8vj595ZU6HHgj9Of2BvrsCDP93Fw8/upvGwK4A48QKjNnqr+xPPDtLW4fnMvNQCRCb6sV8c/nvk4+bWqVKf9Pj55m5eemcj8+fUk6nzoVQ+MhFQFHMMxSlWlTd25dnTU6Ax7R9eV1QR44sV90NWrXIs6ixt18T1NK7l5s4NUle/SIt5W7F2B6F8bG2wYE86V1iIT5klfHOEtV8VEyhO+4al9+z82j/rhkP8AE3o34oNf4N4ilo9NOwpN5xN+RPqBB4vjpo5UiKTyARuuPfu/Lrr9pcLJg7IUbox7ZbnbvPSLQ+44d4iEHBS1ocdI1SLJt2UsEO5/9n/6OIb6FCPpXHd0GjhSkVTLSs2rDXp5hVuqMeiKpNRPTIhiJMOkUk3Ba4w8ErRcE1f63N9B1eOjRZsPY72drNv3eJv6HBupfhJT4KUAbWgFsUxYYt/raAKWFQtni8mNSVwxcGOQrT3830PXxWftjpi2Vz5XrsKq8TFtYPJNeInzgeIy+hCUB2zJveEQBBMIOIlEOPhbKEL61bvW7vwO0BcA71qlRv9ypGwqNPnxSURbR2J1uZZf6Lo11AuRd0pkkibUl3RhMozfmjJvS2Cs/sR7w3xvP8S55746JEFXYcrmCzj6BIcUnN76u0bUzbU2U4TM6KR/AQIUgX8OtCRvCZTW3u+c2V/5f5R6obHCRXa1KOt47DB0kmJdjW0d/ro2NUv/w9pv2x3rUqIWgAAAABJRU5ErkJggg=="
ICON = os.path.join(getattr(sys, "_MEIPASS", os.path.dirname(os.path.abspath(__file__))), "Ikona.ico")
SYSTEMS = ["Windows 10", "Windows 11", "Windows XP", "Windows 7", "Android", "macOS", "Linux", "Ubuntu", "Chromebook", "Custom"]

# Kod wygenerowanego ekranu (CFG jest dopisywane na początku)
PLAYER = r'''
import tkinter as tk
C = CFG
TH = {"Windows 10": ("#0078d7", "white"), "Windows 11": ("#000000", "white"),
      "macOS": ("#000000", "white"), "Linux": ("#111111", "#33ff33"),
      "Ubuntu": ("#300a24", "white"), "Chromebook": ("#ffffff", "#333333")}
kind = C["type"]
X = kind == "Custom"
system = X or kind.startswith("Instalacja") or (kind == "Aktualizacja" and C["target"] == "System")
if X:
    bg, fg, who, verb = C["bg"], C["fg"], C["head"], C["sub"]
elif system:
    bg, fg = (C["bg"], C["fg"]) if C["system"] == "Custom" else TH[C["system"]]
    who = C["title"] if C["system"] == "Custom" else C["system"]
    verb = "Aktualizowanie" if kind == "Aktualizacja" else "Instalowanie"
else:
    bg, fg, who = "#f0f0f0", "black", C["app"]
    verb = {"P": "Pobieranie", "O": "Odinstalowywanie", "A": "Aktualizowanie"}[kind[0]]
PREVIEW = globals().get("PREVIEW", False)
root = tk.Toplevel() if PREVIEW else tk.Tk()
root.title(C["window"] if X else f"{verb} - {who}")
root.configure(bg=bg)
if system and C["full"]:
    root.attributes("-fullscreen", True)
else:
    root.geometry(f'{C["w"]}x{C["h"]}' if X else "640x400")
#COMMON
box = tk.Frame(root, bg=bg)
box.place(relx=.5, rely=int(C["pos"]) / 100 if X else .5, anchor="center")
def label(text, size):
    w = tk.Label(box, text=text, bg=bg, fg=fg, font=(C["font"] if X else "Segoe UI", size), wraplength=560)
    w.pack(pady=6)
    return w
def num(key, default):
    return int(C[key]) if X else default
if X and C.get("imgdata"):
    img = tk.PhotoImage(master=root, data=C["imgdata"])
    img = img.subsample(max(1, -(-img.width() // 300), -(-img.height() // 200)))
    tk.Label(box, image=img, bg=bg).pack()
label(who, num("headsize", 26))
status = label(verb if X else f"{verb}...", 14)
stages = [t for t in C["stages"].splitlines() if t.strip()] if X else []
spin = None
d, thick = num("spinsize", 60), num("thick", 5)
if not system or C["spinner"]:
    spin = tk.Canvas(box, width=d, height=d, bg=bg, highlightthickness=0)
    spin.pack(pady=10)
    arc = spin.create_arc(thick, thick, d - thick, d - thick, style="arc", width=thick,
                          outline=C["spincolor"] if X else fg, extent=100)
bar = None
bw, bh = num("barw", 420), num("barh", 14)
if not system or C["bar"]:
    bar = tk.Canvas(box, width=bw, height=bh, bg=C["trough"] if X else "#888888", highlightthickness=0)
    bar.pack(pady=8)
    fill = bar.create_rectangle(0, 0, 0, bh, fill=C["barcolor"] if X else "#06b025", width=0)
pct = label("0%", 12) if (not system or C["percent"]) else None
det = label("", 11) if kind.startswith("Pobier") else None
if C["message"]:
    label(C["message"], 11)
step, total = 0, max(1, int(C["seconds"] * 1000 / 30))
def tick():
    global step
    if not root.winfo_exists():
        return
    step += 1
    p = min(1, step / total)
    if spin:
        spin.itemconfig(arc, start=(-step * num("speed", 10)) % 360)
    if bar:
        bar.coords(fill, 0, 0, bw * p, bh)
    if stages:
        status.config(text=stages[min(len(stages) - 1, int(p * len(stages)))])
    if pct:
        pct.config(text=f"{int(p * 100)}%")
    if det:
        det.config(text=f"{p * float(C['size']):.1f} MB / {float(C['size']):.0f} MB")
    if p < 1:
        root.after(30, tick)
    elif C["loop"]:
        step = 0
        root.after(1500, tick)
    else:
        label(C["end"] if X else "Zakończono", 14)
        if C["beep"]:
            root.bell()
        if C["autoclose"]:
            root.after(int(float(C["closeafter"]) * 1000), root.destroy)
root.after(int(float(C["delay"]) * 1000), tick)
if not PREVIEW:
    root.mainloop()
'''


LANGS = ["Polski", "English", "Deutsch", "Français", "Español", "Italiano", "Українська"]
ASTYLES = ["Inno Setup", "NSIS", "Windows Installer (MSI)", "Nowoczesny (Windows 11)", "Przeglądarka (web installer)", "Prosty"]
BSTYLES = ["Windows 10/11", "Windows 7/XP (klasyczny)", "Linux (kernel panic)", "macOS (kernel panic)"]
APPKINDS = ("Pobieranie aplikacji", "Odinstalowywanie aplikacji")
THEMES = {
    "Inno Setup": dict(ttk="vista", bg="#f0f0f0", hbg="white", hfg="black", fg="black", sub="#666666", ebg="white",
                       btn="#e1e1e1", acc="#0078d7", hh=65, icon="💿", foot="", side="#1f3c88"),
    "NSIS": dict(ttk="vista", bg="#f0f0f0", hbg="white", hfg="black", fg="black", sub="#666666", ebg="white",
                 btn="#e1e1e1", acc="#0078d7", hh=65, icon="📦", foot="Nullsoft Install System v3.09", side="#37474f"),
    "Windows 11": dict(ttk="clam", bg="#f3f3f3", hbg="#f3f3f3", hfg="#1a1a1a", fg="#1a1a1a", sub="#5c5c5c", ebg="white",
                       btn="#fbfbfb", acc="#0067c0", hh=70, icon="", foot="", side=None),
    "Ciemny": dict(ttk="clam", bg="#1e1e1e", hbg="#252526", hfg="#ffffff", fg="#e6e6e6", sub="#9a9a9a", ebg="#2d2d30",
                   btn="#3a3a3d", acc="#0e639c", hh=66, icon="", foot="", side=None),
    "Windows 98": dict(ttk="clam", bg="#c0c0c0", hbg="#000080", hfg="white", fg="black", sub="#202020", ebg="white",
                       btn="#c0c0c0", acc="#000080", hh=60, icon="💾", foot="", side=None),
    "macOS": dict(ttk="clam", bg="#ececec", hbg="#ececec", hfg="#1d1d1f", fg="#1d1d1f", sub="#6e6e73", ebg="white",
                  btn="#ffffff", acc="#007aff", hh=70, icon="", foot="", side=None)}
def blend(a, b, t):
    ra = [int(a[i:i + 2], 16) for i in (1, 3, 5)]
    rb = [int(b[i:i + 2], 16) for i in (1, 3, 5)]
    return "#%02x%02x%02x" % tuple(int(x + (y - x) * t) for x, y in zip(ra, rb))
NEW = ("Uruchamianie / zamykanie", "Fałszywy pulpit", "Niebieski ekran (BSOD)", "Ekran blokady")
CODES = ["CRITICAL_PROCESS_DIED", "SYSTEM_SERVICE_EXCEPTION", "KERNEL_SECURITY_CHECK_FAILURE",
         "PAGE_FAULT_IN_NONPAGED_AREA", "IRQL_NOT_LESS_OR_EQUAL", "MEMORY_MANAGEMENT"]
SYSDEF = {"Windows 10": (True, False, True), "Windows 11": (True, False, True), "Windows XP": (False, False, True),
          "Windows 7": (False, False, True), "Android": (False, True, True), "macOS": (False, True, False),
          "Linux": (False, False, True), "Ubuntu": (True, False, False), "Chromebook": (True, False, False),
          "Custom": (True, True, True)}
EXITS = ["Escape", "F12", "F11", "F10", "F9", "q"]
DESC = {"Pobieranie aplikacji": "Okno pobierania z paskiem, rozmiarem pliku i czasem.",
        "Odinstalowywanie aplikacji": "Okno usuwania wybranej aplikacji.",
        "Instalacja systemu operacyjnego": "Realistyczny ekran instalacji: Windows, macOS, Linux, Ubuntu, Chromebook.",
        "Aktualizacja": "Realistyczna aktualizacja systemu lub aplikacji.",
        "Uruchamianie / zamykanie": "Ekran startu, zamykania lub ponownego uruchamiania systemu.",
        "Fałszywy pulpit": "Pulpit z ikonami do przeciągania, paskiem zadań i zegarem.",
        "Niebieski ekran (BSOD)": "Ekran błędu krytycznego z kodem zatrzymania i kodem QR.",
        "Ekran blokady": "Ekran blokady z zegarem i datą (bez pola hasła).",
        "Custom": "Własny projekt: teksty, kolory, rozmiary i obrazek."}

COMMON = r'''
root.bind("<Key>", lambda e: root.destroy() if e.keysym == C["exit"] else None)
if C["cursor"]:
    root.config(cursor="none")
if C["top"]:
    root.attributes("-topmost", True)
if float(C["delay"]) > 0:
    root.withdraw()
    root.after(int(float(C["delay"]) * 1000), root.deiconify)
root.after(150, root.focus_force)
if C["noclose"]:
    root.protocol("WM_DELETE_WINDOW", lambda: None)
if C["dblclick"]:
    root.bind("<Double-Button-1>", lambda e: root.destroy())
'''

PLAYER2 = r'''
import tkinter as tk, tkinter.font as tkfont, random, math, time, datetime
C = CFG
LI = {"Polski": 0, "English": 1, "Deutsch": 2, "Français": 3, "Español": 4, "Italiano": 5, "Українська": 6}
li = LI.get(C["lang"], 0)
pl = li == 0
TXR = [
 ("Instalowanie systemu Windows", "Installing Windows", "Windows wird installiert", "Installation de Windows", "Instalando Windows", "Installazione di Windows", "Встановлення Windows"),
 ("Przetwarzanie aktualizacji", "Processing updates", "Updates werden verarbeitet", "Traitement des mises à jour", "Procesando actualizaciones", "Elaborazione degli aggiornamenti", "Обробка оновлень"),
 ("Przygotowywanie aktualizacji", "Getting updates ready", "Updates werden vorbereitet", "Préparation des mises à jour", "Preparando las actualizaciones", "Preparazione degli aggiornamenti", "Підготовка оновлень"),
 ("Zamykanie", "Shutting down", "Wird heruntergefahren", "Arrêt en cours", "Apagando", "Arresto in corso", "Завершення роботи"),
 ("Ponowne uruchamianie", "Restarting", "Neustart wird durchgeführt", "Redémarrage en cours", "Reiniciando", "Riavvio in corso", "Перезавантаження"),
 ("Nie wyłączaj komputera", "Don't turn off your computer", "Schalten Sie den Computer nicht aus", "Ne mettez pas l'ordinateur hors tension", "No apagues el equipo", "Non spegnere il computer", "Не вимикайте комп’ютер"),
 ("Komputer zostanie uruchomiony ponownie kilka razy.", "Your PC will restart several times.", "Der PC wird mehrmals neu gestartet.", "Votre PC va redémarrer plusieurs fois.", "El equipo se reiniciará varias veces.", "Il PC verrà riavviato più volte.", "Комп’ютер перезавантажиться кілька разів."),
 ("Twój komputer może kilkakrotnie się zrestartować.", "Your PC may restart several times.", "Ihr PC wird möglicherweise mehrmals neu gestartet.", "Votre PC peut redémarrer plusieurs fois.", "Es posible que el equipo se reinicie varias veces.", "Il PC potrebbe riavviarsi più volte.", "Комп’ютер може перезавантажитися кілька разів."),
 ("Nie wyłączaj komputera. Trochę to potrwa.", "Don't turn off your PC. This will take a while.", "Schalten Sie den PC nicht aus. Das kann eine Weile dauern.", "Ne mettez pas le PC hors tension. Cela peut prendre un certain temps.", "No apagues el equipo. Esto puede tardar un poco.", "Non spegnere il PC. Potrebbe volerci del tempo.", "Не вимикайте комп’ютер. Це може зайняти деякий час."),
 ("Ukończono {n}%", "{n}% complete", "{n} % abgeschlossen", "{n} % effectué", "{n} % completado", "{n}% completato", "Завершено {n}%"),
 ("Instalowanie systemu Windows...", "Installing Windows...", "Windows wird installiert...", "Installation de Windows...", "Instalando Windows...", "Installazione di Windows...", "Встановлення Windows..."),
 ("Instalowanie aktualizacji Windows...", "Installing Windows updates...", "Windows-Updates werden installiert...", "Installation des mises à jour Windows...", "Instalando actualizaciones de Windows...", "Installazione degli aggiornamenti di Windows...", "Встановлення оновлень Windows..."),
 ("Uruchamianie systemu Windows...", "Starting Windows...", "Windows wird gestartet...", "Démarrage de Windows...", "Iniciando Windows...", "Avvio di Windows...", "Запуск Windows..."),
 ("Zamykanie systemu Windows...", "Shutting down Windows...", "Windows wird heruntergefahren...", "Arrêt de Windows...", "Cerrando Windows...", "Chiusura di Windows...", "Завершення роботи Windows..."),
 ("Ponowne uruchamianie...", "Restarting...", "Neustart...", "Redémarrage...", "Reiniciando...", "Riavvio...", "Перезавантаження..."),
 ("Nie wyłączaj ani nie odłączaj komputera.", "Do not turn off or unplug your computer.", "Schalten Sie den Computer nicht aus und trennen Sie ihn nicht vom Strom.", "N'éteignez pas et ne débranchez pas l'ordinateur.", "No apagues ni desconectes el equipo.", "Non spegnere né scollegare il computer.", "Не вимикайте й не відключайте комп’ютер."),
 ("Instalowanie systemu", "Installing system", "System wird installiert", "Installation du système", "Instalando el sistema", "Installazione del sistema", "Встановлення системи"),
 ("Instalowanie aktualizacji systemu", "Installing system update", "Systemupdate wird installiert", "Installation de la mise à jour du système", "Instalando la actualización del sistema", "Installazione dell’aggiornamento di sistema", "Встановлення оновлення системи"),
 ("Pozostało około {m} min", "About {m} minutes remaining", "Noch ca. {m} Minuten", "Environ {m} minutes restantes", "Quedan unos {m} minutos", "Circa {m} minuti rimanenti", "Залишилося близько {m} хв"),
 ("Instalowanie systemu ChromeOS", "Installing ChromeOS", "ChromeOS wird installiert", "Installation de ChromeOS", "Instalando ChromeOS", "Installazione di ChromeOS", "Встановлення ChromeOS"),
 ("Aktualizacja oprogramowania układowego", "Updating firmware", "Firmware wird aktualisiert", "Mise à jour du micrologiciel", "Actualizando el firmware", "Aggiornamento del firmware", "Оновлення мікропрограми"),
 ("Uruchamianie", "Starting up", "Starten", "Démarrage", "Iniciando", "Avvio", "Запуск"),
 ("Nie wyłączaj ani nie odłączaj urządzenia podczas aktualizacji. Może to potrwać kilka minut.", "Do not turn off or unplug your device during the update. This may take a few minutes.", "Schalten Sie das Gerät während des Updates nicht aus und trennen Sie es nicht vom Strom. Das kann einige Minuten dauern.", "N'éteignez pas et ne débranchez pas l'appareil pendant la mise à jour. Cela peut prendre quelques minutes.", "No apagues ni desconectes el dispositivo durante la actualización. Puede tardar unos minutos.", "Non spegnere né scollegare il dispositivo durante l’aggiornamento. Potrebbero volerci alcuni minuti.", "Не вимикайте й не відключайте пристрій під час оновлення. Це може тривати кілька хвилин."),
 ("Instalowanie aktualizacji", "Installing updates", "Updates werden installiert", "Installation des mises à jour", "Instalando actualizaciones", "Installazione degli aggiornamenti", "Встановлення оновлень"),
 ("Zamykanie systemu", "Shutting down", "System wird heruntergefahren", "Arrêt du système", "Apagando el sistema", "Arresto del sistema", "Завершення роботи системи"),
 ("Konfigurowanie aktualizacji systemu Windows", "Configuring Windows Updates", "Windows-Updates werden konfiguriert", "Configuration des mises à jour Windows", "Configurando actualizaciones de Windows", "Configurazione degli aggiornamenti di Windows", "Налаштування оновлень Windows"),
 ("Krok {k} z 3", "Step {k} of 3", "Schritt {k} von 3", "Étape {k} sur 3", "Paso {k} de 3", "Passaggio {k} di 3", "Крок {k} з 3"),
 ("Napotkaliśmy problem i konieczne jest ponowne uruchomienie komputera. Zbieramy informacje o błędzie, a następnie automatycznie uruchomimy go ponownie.", "Your PC ran into a problem and needs to restart. We're just collecting some error info, and then we'll restart for you.", "Auf Ihrem PC ist ein Problem aufgetreten, und er muss neu gestartet werden. Wir sammeln nur einige Fehlerinformationen und starten dann neu.", "Votre PC a rencontré un problème et doit redémarrer. Nous collectons simplement des informations sur l'erreur, puis nous redémarrerons pour vous.", "Tu equipo ha tenido un problema y debe reiniciarse. Solo estamos recopilando información del error y, después, se reiniciará automáticamente.", "Si è verificato un problema e il PC deve essere riavviato. Stiamo raccogliendo alcune informazioni sull’errore, quindi verrà riavviato automaticamente.", "На вашому ПК виникла проблема, і його потрібно перезавантажити. Ми збираємо інформацію про помилку, після чого комп’ютер перезавантажиться автоматично."),
 ("{n}% ukończono", "{n}% complete", "{n} % abgeschlossen", "{n} % terminé", "{n} % completado", "{n}% completato", "Завершено {n}%"),
 ("Więcej informacji o tym problemie i możliwych poprawkach: https://www.windows.com/stopcode\n\nJeśli kontaktujesz się z pomocą techniczną, podaj jej te informacje:\nKod zatrzymania: ", "For more information about this issue and possible fixes, visit https://www.windows.com/stopcode\n\nIf you call a support person, give them this info:\nStop code: ", "Weitere Informationen zu diesem Problem und möglichen Lösungen: https://www.windows.com/stopcode\n\nWenn Sie den Support kontaktieren, geben Sie diese Informationen an:\nStoppcode: ", "Pour plus d'informations sur ce problème et les solutions possibles : https://www.windows.com/stopcode\n\nSi vous contactez le support, donnez-lui ces informations :\nCode d'arrêt : ", "Para obtener más información sobre este problema y posibles soluciones, visita https://www.windows.com/stopcode\n\nSi llamas a soporte, proporciónales esta información:\nCódigo de detención: ", "Per ulteriori informazioni su questo problema e le possibili soluzioni, visita https://www.windows.com/stopcode\n\nSe contatti l’assistenza, fornisci queste informazioni:\nCodice di arresto: ", "Докладніше про цю проблему та можливі виправлення: https://www.windows.com/stopcode\n\nЯкщо звертаєтеся до служби підтримки, повідомте їм цю інформацію:\nКод зупинки: "),
 ("Czynności", "Activities", "Aktivitäten", "Activités", "Actividades", "Attività", "Діяльність"),
 ("Plik   Edycja   Widok   Idź   Okno   Pomoc", "File   Edit   View   Go   Window   Help", "Ablage   Bearbeiten   Darstellung   Gehe zu   Fenster   Hilfe", "Fichier   Édition   Présentation   Aller   Fenêtre   Aide", "Archivo   Edición   Visualización   Ir   Ventana   Ayuda", "File   Modifica   Vista   Vai   Finestra   Aiuto", "Файл   Редагувати   Вигляд   Перехід   Вікно   Довідка"),
 ("Pobieranie", "Downloading", "Download", "Téléchargement", "Descargando", "Download", "Завантаження"),
 ("Proszę czekać, trwa pobieranie programu {app}.", "Please wait while {app} is being downloaded.", "Bitte warten Sie, während {app} heruntergeladen wird.", "Veuillez patienter pendant le téléchargement de {app}.", "Espere mientras se descarga {app}.", "Attendere il download di {app}.", "Зачекайте, поки завантажується {app}."),
 ("Pobieranie: {f}", "Downloading: {f}", "Herunterladen: {f}", "Téléchargement : {f}", "Descargando: {f}", "Download: {f}", "Завантаження: {f}"),
 ("Odinstalowywanie", "Uninstalling", "Deinstallation", "Désinstallation", "Desinstalando", "Disinstallazione", "Видалення"),
 ("Proszę czekać, trwa usuwanie programu {app} z komputera.", "Please wait while {app} is removed from your computer.", "Bitte warten Sie, während {app} von Ihrem Computer entfernt wird.", "Veuillez patienter pendant la suppression de {app} de votre ordinateur.", "Espere mientras se quita {app} de su equipo.", "Attendere la rimozione di {app} dal computer.", "Зачекайте, поки {app} видаляється з вашого комп’ютера."),
 ("Usuwanie: {f}", "Removing: {f}", "Entfernen: {f}", "Suppression : {f}", "Quitando: {f}", "Rimozione: {f}", "Видалення: {f}"),
 ("Aktualizowanie", "Updating", "Aktualisierung", "Mise à jour", "Actualizando", "Aggiornamento", "Оновлення"),
 ("Proszę czekać, trwa aktualizowanie programu {app}.", "Please wait while {app} is being updated.", "Bitte warten Sie, während {app} aktualisiert wird.", "Veuillez patienter pendant la mise à jour de {app}.", "Espere mientras se actualiza {app}.", "Attendere l’aggiornamento di {app}.", "Зачекайте, поки {app} оновлюється."),
 ("Aktualizowanie: {f}", "Updating: {f}", "Aktualisieren: {f}", "Mise à jour : {f}", "Actualizando: {f}", "Aggiornamento: {f}", "Оновлення: {f}"),
 ("Anuluj", "Cancel", "Abbrechen", "Annuler", "Cancelar", "Annulla", "Скасувати"),
 ("Dalej >", "Next >", "Weiter >", "Suivant >", "Siguiente >", "Avanti >", "Далі >"),
 ("< Wstecz", "< Back", "< Zurück", "< Précédent", "< Atrás", "< Indietro", "< Назад"),
 ("Zakończono", "Finished", "Fertig", "Terminé", "Finalizado", "Completato", "Завершено"),
 ("Pobrano {a} MB z {b} MB", "{a} MB of {b} MB", "{a} MB von {b} MB", "{a} Mo sur {b} Mo", "{a} MB de {b} MB", "{a} MB di {b} MB", "{a} МБ із {b} МБ"),
 ("Wersja {v}", "Version {v}", "Version {v}", "Version {v}", "Versión {v}", "Versione {v}", "Версія {v}"),
 ("Pokaż szczegóły", "Show details", "Details anzeigen", "Afficher les détails", "Mostrar detalles", "Mostra dettagli", "Показати подробиці"),
 ("Instalator — {app}", "Setup - {app}", "Setup - {app}", "Installation - {app}", "Instalación - {app}", "Installazione - {app}", "Встановлення — {app}"),
]
MACKP = ["Musisz ponownie uruchomić komputer. Przytrzymaj przycisk zasilania, aż komputer się wyłączy, a następnie naciśnij go ponownie.",
         "You need to restart your computer. Hold down the Power button until it turns off, then press the Power button again.",
         "Sie müssen den Computer neu starten. Halten Sie den Ein-/Ausschalter gedrückt, bis er ausgeschaltet ist, und drücken Sie ihn dann erneut.",
         "Vous devez redémarrer votre ordinateur. Maintenez le bouton d'alimentation enfoncé jusqu'à l'extinction, puis appuyez de nouveau dessus.",
         "Debes reiniciar el ordenador. Mantén pulsado el botón de encendido hasta que se apague y, a continuación, púlsalo de nuevo.",
         "È necessario riavviare il computer. Tenere premuto il pulsante di accensione fino a spegnere il computer, quindi premerlo di nuovo.",
         "Потрібно перезавантажити комп’ютер. Утримуйте кнопку живлення, доки комп’ютер не вимкнеться, а потім натисніть її знову."]
TX = {r[0]: r for r in TXR}
def T(p, e):
    r = TX.get(p)
    return r[li] if r else (p if pl else e)
kind, S = C["type"], C["system"]
PREVIEW = globals().get("PREVIEW", False)
root = tk.Toplevel() if PREVIEW else tk.Tk()
root.title("LoadingCreate")
#COMMON
APPK = kind in ("Pobieranie aplikacji", "Odinstalowywanie aplikacji") or (kind == "Aktualizacja" and C["target"] == "Aplikacja")
AST = C["astyle"]
SZ = {"Inno Setup": (520, 400), "NSIS": (520, 400), "Windows Installer (MSI)": (500, 380),
      "Nowoczesny (Windows 11)": (600, 380), "Przeglądarka (web installer)": (480, 320), "Prosty": (480, 260)}
if APPK:
    W, H = SZ.get(AST, (520, 400))
    root.geometry(f"{W}x{H}+{(root.winfo_screenwidth() - W) // 2}+{(root.winfo_screenheight() - H) // 3}")
    root.resizable(False, False)
elif C["full"]:
    root.attributes("-fullscreen", True)
    W, H = root.winfo_screenwidth(), root.winfo_screenheight()
else:
    W, H = int(C["w"]), int(C["h"])
    root.geometry(f"{W}x{H}")
cx, fs, FONT = W // 2, max(11, int(H / 55 * int(C["o_scale"]) / 100)), C["o_font"].strip() or C["font"]
sec, static = float(C["seconds"]), kind in ("Fałszywy pulpit", "Ekran blokady")
act = "update" if kind == "Aktualizacja" else "install"
if kind.startswith("Uruch"):
    act = {"Zamykanie": "off", "Ponowne uruchamianie": "restart"}.get(C["action"], "boot")
ex = act in ("install", "update")
BG = {"Windows 10": "#2b79d8", "Windows 11": "#000000", "Windows XP": "#6a7edc", "Windows 7": "#000000",
      "Android": "#3283e6", "macOS": "#000000", "Linux": "#000000", "Ubuntu": "#2c001e", "Chromebook": "#202020"}
bg = BG.get(S, "#000000")
if S == "Windows 10" and act == "boot":
    bg = "#000000"
if kind.startswith("Niebieski"):
    bg = "#0078d7"
FG = "#cccccc" if S == "Linux" else "white"
if C["o_bg"]:
    bg = C["o_bg"]
if C["o_fg"]:
    FG = C["o_fg"]
cv = tk.Canvas(root, bg=bg, highlightthickness=0)
cv.pack(fill="both", expand=True)
DAYS = ["poniedziałek", "wtorek", "środa", "czwartek", "piątek", "sobota", "niedziela"]
MON = ["stycznia", "lutego", "marca", "kwietnia", "maja", "czerwca", "lipca", "sierpnia", "września",
       "października", "listopada", "grudnia"]
DMT = [(DAYS, MON, "{d}, {n} {m}"),
       ("Monday Tuesday Wednesday Thursday Friday Saturday Sunday".split(), "January February March April May June July August September October November December".split(), "{d}, {m} {n}"),
       ("Montag Dienstag Mittwoch Donnerstag Freitag Samstag Sonntag".split(), "Januar Februar März April Mai Juni Juli August September Oktober November Dezember".split(), "{d}, {n}. {m}"),
       ("lundi mardi mercredi jeudi vendredi samedi dimanche".split(), "janvier février mars avril mai juin juillet août septembre octobre novembre décembre".split(), "{d} {n} {m}"),
       ("lunes martes miércoles jueves viernes sábado domingo".split(), "enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre".split(), "{d}, {n} de {m}"),
       ("lunedì martedì mercoledì giovedì venerdì sabato domenica".split(), "gennaio febbraio marzo aprile maggio giugno luglio agosto settembre ottobre novembre dicembre".split(), "{d} {n} {m}"),
       ("понеділок вівторок середа четвер пʼятниця субота неділя".split(), "січня лютого березня квітня травня червня липня серпня вересня жовтня листопада грудня".split(), "{d}, {n} {m}")]
SVC = ["Journal Service", "Network Manager", "D-Bus System Message Bus", "Login Service", "Disk Manager",
       "Time & Date Service", "GNOME Display Manager", "User Manager for UID 1000", "Authorization Manager",
       "OpenBSD Secure Shell server", "Firewall", "Bluetooth service"]
PKG = ["libc6", "openssl", "linux-image-generic", "systemd", "python3", "libssl3", "firefox", "nano", "curl",
       "bash", "apt", "grub-pc", "tzdata", "vim", "gnome-shell", "snapd"]
def ctext(y, text, size, bold=False, fill=None, font=None):
    return cv.create_text(cx, y, text=text, fill=fill or FG, justify="center", width=W * .8,
                          font=(font or FONT, size, "bold" if bold else "normal"))
def pc(p):
    return int(p * 100)
def pct_text(p):
    return T("Ukończono {n}%", "{n}% complete").format(n=pc(p))
def mix(col, k):
    r, g, b = (int(col[i:i + 2], 16) for i in (1, 3, 5))
    return "#%02x%02x%02x" % (int(r * k), int(g * k), int(b * k))
def mkbar(y, w, h, track, color):
    w = int(w * int(C["o_bar"]) / 100)
    color = C["o_accent"] or color
    x0 = cx - w // 2
    cv.create_rectangle(x0, y, x0 + w, y + h, fill=track, width=0)
    f = cv.create_rectangle(x0, y, x0, y + h, fill=color, width=0)
    return lambda p: cv.coords(f, x0, y, x0 + w * p, y + h)
def wall():
    for i in range(40):
        cv.create_rectangle(0, H * i // 40, W, H * (i + 1) // 40 + 1, fill=mix(C["bg"], 1 - i * .015), width=0)
def now_txt():
    n = datetime.datetime.now()
    dl, ml, fmt = DMT[li]
    d = fmt.format(d=dl[n.weekday()], n=n.day, m=ml[n.month - 1])
    return n.strftime("%H:%M"), d, n.strftime("%d.%m.%Y")
def emo(n):
    n = n.lower()
    for k, v in (("kosz", "🗑"), ("trash", "🗑"), ("komputer", "🖥"), ("computer", "🖥"), ("przegl", "🌐"),
                 ("brow", "🌐"), ("dokument", "📁"), ("folder", "📁"), ("gry", "🎮"), ("game", "🎮"),
                 ("muz", "🎵"), ("music", "🎵")):
        if k in n:
            return v
    return "📄"
def head():
    if S in ("Windows 10", "Windows 11"):
        return TT({"install": T("Instalowanie systemu Windows", "Installing Windows"),
                "update": T("Trwa aktualizowanie", "Working on updates"), "boot": "",
                "off": T("Zamykanie", "Shutting down"), "restart": T("Ponowne uruchamianie", "Restarting")}[act])
    return TT({"install": T("Instalowanie systemu", "Installing system"),
            "update": T("Instalowanie aktualizacji", "Installing updates"),
            "boot": T("Uruchamianie", "Starting up"), "off": T("Zamykanie systemu", "Shutting down"),
            "restart": T("Ponowne uruchamianie", "Restarting")}[act])
def spin(ds, y, t):
    for i, d in enumerate(ds):
        a = t * 4 - i * .55
        x, yy = cx + 24 * math.cos(a), y + 24 * math.sin(a)
        cv.coords(d, x - 4, yy - 4, x + 4, yy + 4)

sc = H / 1080
def blend(a, b, t):
    ra = [int(a[i:i + 2], 16) for i in (1, 3, 5)]
    rb = [int(b[i:i + 2], 16) for i in (1, 3, 5)]
    return "#%02x%02x%02x" % tuple(int(x + (y - x) * t) for x, y in zip(ra, rb))
def fam(*names):
    if C["o_font"].strip():
        return C["o_font"].strip()
    have = set(tkfont.families())
    return next((n for n in names if n in have), FONT)
def msg(default):
    return C["message"].strip() or default
def TT(x):
    return C["o_title"].strip() or x
def LOGO(n0):
    if not C["logo"]:
        for i in cv.find_all()[n0:]:
            cv.delete(i)
def FS(n):
    return max(6, int(n * int(C["o_scale"]) / 100))
def rrect(x0, y0, x1, y1, r, fill):
    pts = [x0 + r, y0, x1 - r, y0, x1, y0, x1, y0 + r, x1, y1 - r, x1, y1, x1 - r, y1, x0 + r, y1,
           x0, y1, x0, y1 - r, x0, y0 + r, x0, y0]
    return cv.create_polygon(pts, smooth=True, fill=fill, width=0)
def mkdots(n):
    return [cv.create_oval(0, 0, 0, 0, fill=C["o_accent"] or FG, width=0) for _ in range(n)]
def spin_arc(ds, y, t):
    for i, d in enumerate(ds):
        a = t * 5 - i * .4
        ss = int(C["o_spin"]) / 100
        r = max(1.5, 3.6 - i * .45) * sc * ss
        x, yy = cx + 20 * sc * ss * math.cos(a), y + 20 * sc * ss * math.sin(a)
        cv.coords(d, x - r, yy - r, x + r, yy + r)
def wtitle():
    return TT({"install": T("Instalowanie systemu Windows", "Installing Windows"),
            "update": T("Przetwarzanie aktualizacji", "Processing updates") if S == "Windows 10"
            else T("Przygotowywanie aktualizacji", "Getting updates ready"),
            "boot": "", "off": T("Zamykanie", "Shutting down"),
            "restart": T("Ponowne uruchamianie", "Restarting")}[act])

def win():
    w11 = S == "Windows 10"  # układ niebieski ("Przetwarzanie aktualizacji"); Windows 11 = czarny, 3 linie
    ds = mkdots(6 if w11 else 5) if C["spinner"] else []
    y = H * (.5 if act == "boot" else .355)
    l1 = ctext(H * (.424 if w11 else .411), "", fs + 2)
    l2 = ctext(H * (.457 if w11 else .444), "", fs + 2)
    if ex:
        if not w11:
            ctext(H * .477, T("Nie wyłączaj komputera", "Don't turn off your computer"), fs + 2)
        ctext(H * .885, msg(T("Komputer zostanie uruchomiony ponownie kilka razy.", "Your PC will restart several times.")
                            if w11 else T("Twój komputer może kilkakrotnie się zrestartować.",
                                          "Your PC may restart several times.")), fs + 2)
    sb = mkbar(H * .6, W // 5, 4, "#5b9be6" if w11 else "#333333", "white") if C["bar"] else None
    def u(p, t):
        spin_arc(ds, y, t)
        if w11:
            cv.itemconfig(l1, text=wtitle() + (f" {pc(p)}%" if ex and C["percent"] else ""))
            cv.itemconfig(l2, text=T("Nie wyłączaj komputera. Trochę to potrwa.",
                                     "Don't turn off your PC. This will take a while.") if ex else "")
        else:
            cv.itemconfig(l1, text=wtitle())
            cv.itemconfig(l2, text=pct_text(p) if ex and C["percent"] else "")
        if sb:
            sb(p)
    return u

def winxp():
    k = sc
    for i in range(10):
        r = (340 - i * 30) * k
        cv.create_oval(140 * k - r, 200 * k - r, 140 * k + r, 200 * k + r,
                       fill=blend("#6a7edc", "#a3b4ef", i / 9), width=0)
    cv.create_rectangle(0, 0, W, H * .102, fill="#23289a", width=0)
    cv.create_rectangle(0, H * .102, W, H * .102 + 3 * k, fill="#d0daf8", width=0)
    for i in range(40):
        cv.create_rectangle(W * i // 40, H * .878, W * (i + 1) // 40 + 1, H,
                            fill=blend("#4130a9", "#24289a", i / 39), width=0)
    cv.create_rectangle(0, H * .878, W, H * .878 + 3 * k, fill="#e0892b", width=0)
    n0 = len(cv.find_all())
    px, py = W * .63, H * .435
    for pts, col in (([(-46, -50), (-6, -58), (-12, -14), (-50, -8)], "#e8641c"),
                     ([(2, -56), (42, -48), (36, -8), (-4, -14)], "#7dba2a"),
                     ([(-48, 0), (-8, -8), (-14, 38), (-52, 34)], "#5b73b9"),
                     ([(-2, -6), (38, 0), (32, 44), (-8, 38)], "#f1c11a")):
        cv.create_polygon([v for x, y in pts for v in (px + x * k, py + y * k)], smooth=True, fill=col, width=0)
    F = fam("Tahoma", "Segoe UI")
    cv.create_text(px - 140 * k, py + 35 * k, anchor="w", text="Microsoft", fill="white", font=(F, max(8, int(fs * .6))))
    cv.create_text(px - 140 * k, py + 65 * k, anchor="w", text="Windows", fill="white", font=(F, int(H / 33), "bold"))
    cv.create_text(px + 66 * k, py + 52 * k, anchor="w", text="xp", fill="#e8531c", font=(F, int(H / 50), "bold"))
    LOGO(n0)
    title = TT({"install": T("Instalowanie systemu Windows...", "Installing Windows..."),
             "update": T("Instalowanie aktualizacji Windows...", "Installing Windows updates..."),
             "boot": T("Uruchamianie systemu Windows...", "Starting Windows..."),
             "off": T("Zamykanie systemu Windows...", "Shutting down Windows..."),
             "restart": T("Ponowne uruchamianie...", "Restarting...")}[act])
    l1 = cv.create_text(W * .682, H * .567, anchor="e", fill="white", font=(F, fs + 1), text="")
    cv.create_text(W * .682, H * .599, anchor="e", fill="white", font=(F, fs + 1),
                   text=msg(T("Nie wyłączaj ani nie odłączaj komputera.", "Do not turn off or unplug your computer."))
                   if ex else "")
    def u(p, t):
        cv.itemconfig(l1, text=title + (f" {pc(p)}%" if ex and C["percent"] else ""))
    return u

def android():
    k, y0 = sc, H * .414
    F = fam("Roboto", "Arial", "Segoe UI")
    n0 = len(cv.find_all())
    cv.create_arc(cx - 56 * k, y0 - 89 * k, cx + 56 * k, y0 + 1 * k, start=0, extent=180, fill="white", width=0)
    for sx in (-1, 1):
        cv.create_oval(cx + sx * 24 * k - 6 * k, y0 - 72 * k, cx + sx * 24 * k + 6 * k, y0 - 60 * k, fill=bg, width=0)
        cv.create_line(cx + sx * 35 * k, y0 - 99 * k, cx + sx * 27 * k, y0 - 85 * k, fill="white",
                       width=max(2, 3 * k), capstyle="round")
        rrect(cx + sx * 76 * k - 12 * k, y0 - 36 * k, cx + sx * 76 * k + 12 * k, y0 + 36 * k, 12 * k, "white")
        rrect(cx + sx * 23 * k - 12 * k, y0 + 50 * k, cx + sx * 23 * k + 12 * k, y0 + 100 * k, 12 * k, "white")
    rrect(cx - 56 * k, y0 - 46 * k, cx + 56 * k, y0 + 58 * k, 8 * k, "white")
    if ex:
        r = 15 * k
        for a0 in (40, 220):
            cv.create_arc(cx - r, y0 + k - r, cx + r, y0 + k + r, start=a0, extent=130, style="arc",
                          outline=bg, width=max(3, 4 * k))
            ae = math.radians(a0 + 130)
            qx, qy = cx + r * math.cos(ae), y0 + k - r * math.sin(ae)
            tx, ty, nx, ny = -math.sin(ae), -math.cos(ae), math.cos(ae), -math.sin(ae)
            cv.create_polygon(qx + tx * 9 * k, qy + ty * 9 * k, qx + nx * 6 * k, qy + ny * 6 * k,
                              qx - nx * 6 * k, qy - ny * 6 * k, fill=bg, width=0)
    LOGO(n0)
    x0 = cx - 162 * k
    title = TT({"install": T("Instalowanie systemu", "Installing system"),
             "update": T("Instalowanie aktualizacji systemu", "Installing system update"), "boot": "",
             "off": T("Zamykanie", "Shutting down"), "restart": T("Ponowne uruchamianie", "Restarting")}[act])
    cv.create_text(x0, H * .615, anchor="w", fill="white", font=(F, fs + 1), text=title)
    pt = cv.create_text(x0, H * .648, anchor="w", fill="white", font=(F, fs + 1), text="")
    bar = mkbar(H * .676, int(324 * k), max(3, int(5 * k)), "#6aa6ef", "white") if C["bar"] and ex else (lambda p: None)
    def u(p, t):
        cv.itemconfig(pt, text=f"{pc(p)}%" if ex and C["percent"] else "")
        bar(p)
    return u

def win7():
    ctext(H * .42, T("Konfigurowanie aktualizacji systemu Windows", "Configuring Windows Updates")
          if act == "update" else head(), fs + 5)
    st, pt = ctext(H * .5, "", fs + 1), ctext(H * .55, "", fs + 1)
    if ex:
        ctext(H * .6, T("Nie wyłączaj komputera", "Do not turn off your computer"), fs + 1)
    def u(p, t):
        if ex:
            k = min(3, int(p * 3) + 1)
            cv.itemconfig(st, text=T("Krok {k} z 3", "Step {k} of 3").format(k=k))
            if C["percent"]:
                cv.itemconfig(pt, text=pct_text(p))
    return u

def mac():
    k, x, y = sc, cx, H * .483
    def ov(x0, y0, x1, y1, col="white"):
        cv.create_oval(x + x0 * k, y + y0 * k, x + x1 * k, y + y1 * k, fill=col, width=0)
    n0 = len(cv.find_all())
    ov(-17, -9, 2, 19)
    ov(-2, -9, 17, 19)
    ov(-12, -2, 12, 20)
    ov(-4, -13, 4, -6, "black")
    ov(10, -11, 24, 3, "black")
    cv.create_polygon([v for qx, qy in ((1, -12), (3, -21), (11, -24), (10, -16), (5, -12))
                       for v in (x + qx * k, y + qy * k)], smooth=True, fill="white", width=0)
    LOGO(n0)
    b = mkbar(H * .532, int(140 * k), max(3, int(5 * k)), "#4d4d4d", "white") if C["bar"] else (lambda p: None)
    st = ctext(H * .6, "", fs - 1, fill="#9a9a9a")
    def u(p, t):
        b(p)
        if ex and C["percent"]:
            m = max(1, math.ceil(sec * (1 - p) / 60))
            cv.itemconfig(st, text=T("Pozostało około {m} min", "About {m} minutes remaining").format(m=m))
    return u

def chrome():
    k = sc
    F = fam("Arial", "Roboto", "Segoe UI")
    L, R = cx - 481 * k, cx + 481 * k
    for yy in (H * .257, H * .742):
        cv.create_line(L, yy, R, yy, fill="#8c8c8c")
    n0 = len(cv.find_all())
    lx, ly, r = L + 16 * k, H * .2325, 14 * k
    for a0, col in ((30, "#ea4335"), (150, "#34a853"), (270, "#fbbc05")):
        cv.create_arc(lx - r, ly - r, lx + r, ly + r, start=a0, extent=120, fill=col, width=0)
    cv.create_oval(lx - 7 * k, ly - 7 * k, lx + 7 * k, ly + 7 * k, fill="white", width=0)
    cv.create_oval(lx - 5 * k, ly - 5 * k, lx + 5 * k, ly + 5 * k, fill="#4285f4", width=0)
    cv.create_text(L + 38 * k, ly, anchor="w", text="chromeOS", fill="white", font=(F, fs + 3))
    LOGO(n0)
    sx, sy, rr = cx - 260 * k, H * .501, 28 * k
    segs = [cv.create_arc(sx - rr, sy - rr, sx + rr, sy + rr, start=i * 30 + 5, extent=20, style="arc",
                          width=max(4, 7 * k), outline="#777777") for i in range(12)] if C["spinner"] else []
    x0 = cx - 193 * k
    title = TT({"install": T("Instalowanie systemu ChromeOS", "Installing ChromeOS"),
             "update": T("Aktualizacja oprogramowania układowego", "Updating firmware"),
             "boot": T("Uruchamianie", "Starting up"), "off": T("Zamykanie", "Shutting down"),
             "restart": T("Ponowne uruchamianie", "Restarting")}[act])
    tl = cv.create_text(x0, H * .451, anchor="w", fill="white", font=(F, fs + 1), text="")
    if ex:
        cv.create_text(x0, H * .532, anchor="w", width=500 * k, fill="white", font=(F, fs + 1),
                       text=msg(T("Nie wyłączaj ani nie odłączaj urządzenia podczas aktualizacji. Może to potrwać kilka minut.",
                                  "Do not turn off or unplug your device during the update. This may take a few minutes.")))
    def u(p, t):
        for i, sg in enumerate(segs):
            cv.itemconfig(sg, outline=blend("#ffffff", "#555555", ((i - int(t * 10)) % 12) / 11))
        cv.itemconfig(tl, text=title + (f" {pc(p)}%" if ex and C["percent"] else ""))
    return u

def ubuntu():
    k = sc
    F = fam("Ubuntu", "Ubuntu Light", "Segoe UI")
    n0 = len(cv.find_all())
    cv.create_text(cx - 9 * k, H * .486, text="ubuntu", fill="white", font=(F, int(H / 17)))
    lx, ly = cx + 153 * k, H * .472
    cv.create_oval(lx - 10 * k, ly - 10 * k, lx + 10 * k, ly + 10 * k, outline="white", width=max(2, 4 * k))
    for a in (30, 150, 270):
        dx, dy = lx + 15 * k * math.cos(math.radians(a)), ly - 15 * k * math.sin(math.radians(a))
        cv.create_oval(dx - 3.5 * k, dy - 3.5 * k, dx + 3.5 * k, dy + 3.5 * k, fill="white", width=0)
    LOGO(n0)
    dd = [cv.create_oval(cx + (i - 2) * 44 * k - 4 * k, H * .555 - 4 * k, cx + (i - 2) * 44 * k + 4 * k,
                         H * .555 + 4 * k, fill="white", width=0) for i in range(5)]
    st = ctext(H * .62, "", fs - 1, fill="#bbbbbb")
    def u(p, t):
        for i, d in enumerate(dd):
            cv.itemconfig(d, fill="#e2430c" if i == int(t * 3) % 5 else "white")
        cv.itemconfig(st, text=(head() + f"  {pc(p)}%") if ex and C["percent"] else "")
    return u

def linux():
    fz = max(9, H // 70)
    rows = int(H / (fz * 1.9))
    out, n = [], [0]
    tx = cv.create_text(10, 8, anchor="nw", fill=FG, font=("Consolas", fz), text="")
    pb = cv.create_text(10, H - 8, anchor="sw", fill=FG, font=("Consolas", fz), text="")
    total = max(40, int(sec * 8))
    def line(i, p):
        s, k = random.choice(SVC), random.choice(PKG)
        if act == "boot":
            return f"[  OK  ] Started {s}."
        if act in ("off", "restart"):
            return f"[  OK  ] Stopped {s}."
        if p < .3:
            return (f"Get:{i} http://archive.ubuntu.com/ubuntu jammy-updates/main amd64 {k} amd64 "
                    f"{random.randint(1, 9)}.{random.randint(0, 40)}-{random.randint(1, 9)}ubuntu1 [{random.randint(20, 3000)} kB]")
        return f"Unpacking {k} ..." if p < .7 else f"Setting up {k} ..."
    def u(p, t):
        while n[0] < p * total:
            n[0] += 1
            out.append(line(n[0], p))
        cv.itemconfig(tx, text="\n".join(out[-rows:]))
        if ex:
            k = int(p * 40)
            cv.itemconfig(pb, text=f"Progress: [{pc(p):3d}%] [" + "#" * k + "." * (40 - k) + "]")
    return u

drag = {}
def press(e):
    t = [x for x in cv.gettags("current") if x.startswith("ic")]
    drag.update(t=t[0] if t else None, x=e.x, y=e.y)
def move(e):
    if drag.get("t"):
        cv.move(drag["t"], e.x - drag["x"], e.y - drag["y"])
        drag.update(x=e.x, y=e.y)

def desktop():
    ds = S if S in ("Windows 10", "Windows 11", "macOS", "Ubuntu") else "Windows 10"
    wall()
    names = [s.strip() for s in C["icons"].split(",") if s.strip()]
    top, left = (34 if ds in ("macOS", "Ubuntu") else 10), (80 if ds == "Ubuntu" else 20)
    per = max(1, (H - top - 90) // 95)
    for i, nm in enumerate(names):
        x, y = left + 40 + (i // per) * 90, top + 45 + (i % per) * 95
        cv.create_text(x, y, text=emo(nm), font=("Segoe UI Emoji", 28), fill="white", tags=(f"ic{i}",))
        cv.create_text(x, y + 38, text=nm, font=(FONT, 9), fill="white", width=84, tags=(f"ic{i}",))
    ic, ck = ["🌐", "📁", "🖥", "🎵"], None
    if ds.startswith("Windows"):
        cv.create_rectangle(0, H - 40, W, H, fill="#1c1c1c", width=0)
        x0 = cx - 110 if ds == "Windows 11" else 0
        for a in range(2):
            for b in range(2):
                cv.create_rectangle(x0 + 14 + a * 11, H - 28 + b * 11, x0 + 23 + a * 11, H - 19 + b * 11,
                                    fill="#4cc2ff", width=0)
        for i, e in enumerate(ic):
            cv.create_text(x0 + 66 + i * 44, H - 20, text=e, font=("Segoe UI Emoji", 15), fill="white")
        ck = cv.create_text(W - 12, H - 20, anchor="e", fill="white", font=(FONT, 9), justify="right", text="")
    elif ds == "macOS":
        cv.create_rectangle(0, 0, W, 26, fill="#d8d8d8", width=0)
        cv.create_text(14, 13, anchor="w", font=(FONT, 10), fill="black", text="Finder    " +
                       T("Plik   Edycja   Widok   Idź   Okno   Pomoc", "File   Edit   View   Go   Window   Help"))
        ck = cv.create_text(W - 12, 13, anchor="e", fill="black", font=(FONT, 10), text="")
        cv.create_rectangle(cx - 190, H - 80, cx + 190, H - 10, fill="#e0e0e0", outline="#bbbbbb")
        for i, e in enumerate(ic + ["⚙", "🗑"]):
            cv.create_text(cx - 150 + i * 60, H - 45, text=e, font=("Segoe UI Emoji", 26))
    else:
        cv.create_rectangle(0, 0, W, 28, fill="#1b1b1b", width=0)
        cv.create_text(14, 14, anchor="w", text=T("Czynności", "Activities"), fill="white", font=(FONT, 10))
        ck = cv.create_text(cx, 14, fill="white", font=(FONT, 10), text="")
        cv.create_rectangle(0, 28, 64, H, fill="#2a2a2a", width=0)
        for i, e in enumerate(ic + ["⚙"]):
            cv.create_text(32, 70 + i * 60, text=e, font=("Segoe UI Emoji", 22), fill="white")
    cv.bind("<ButtonPress-1>", press)
    cv.bind("<B1-Motion>", move)
    def u(p, t):
        if C["clock"] and ck:
            a, b, c3 = now_txt()
            cv.itemconfig(ck, text=f"{a}\n{c3}" if ds.startswith("Windows") else a)
    return u

def lock():
    wall()
    a, b, _ = now_txt()
    w = S.startswith("Windows")
    x, y = (60, H - 160) if w else (cx, H * .35)
    t1 = cv.create_text(x, y, anchor="sw" if w else "center", text=a, fill="white", font=(FONT, H // 9))
    t2 = cv.create_text(x, y + 10 if w else y + H // 10, anchor="nw" if w else "center", text=b,
                        fill="white", font=(FONT, H // 28))
    def u(p, t):
        a, b, _ = now_txt()
        cv.itemconfig(t1, text=a)
        cv.itemconfig(t2, text=b)
    return u

def bsod_text(st):
    code = C["code"]
    mono = fam("Lucida Console", "Consolas", "DejaVu Sans Mono")
    if st.startswith("Windows 7"):
        cv.configure(bg="#0000aa")
        txt = ("A problem has been detected and Windows has been shut down to prevent damage\nto your computer.\n\n" + code +
               "\n\nIf this is the first time you've seen this Stop error screen,\nrestart your computer. If this screen appears again, follow\nthese steps:\n\n"
               "Check to make sure any new hardware or software is properly installed.\nIf this is a new installation, ask your hardware or software manufacturer\n"
               "for any Windows updates you might need.\n\nIf problems continue, disable or remove any newly installed hardware\nor software. Disable BIOS memory options such as caching or shadowing.\n"
               "If you need to use Safe Mode to remove or disable components, restart\nyour computer, press F8 to select Advanced Startup Options, and then\nselect Safe Mode.\n\n"
               "Technical information:\n\n*** STOP: 0x0000007B (0xF78D2524,0xC0000034,0x00000000,0x00000000)\n")
        cv.create_text(W * .08, H * .06, anchor="nw", text=txt, fill="white", font=(mono, max(9, H // 52)))
    elif st.startswith("Linux"):
        cv.configure(bg="black")
        lines = ["[    3.141592] Kernel panic - not syncing: VFS: Unable to mount root fs on unknown-block(0,0)",
                 "[    3.141601] CPU: 0 PID: 1 Comm: swapper/0 Not tainted 5.15.0-91-generic #101-Ubuntu",
                 "[    3.141606] Hardware name: Generic PC (i440FX + PIIX, 1996), BIOS 1.15.0-1 04/01/2014",
                 "[    3.141611] Call Trace:", "[    3.141614]  <TASK>", "[    3.141617]  dump_stack_lvl+0x4a/0x63",
                 "[    3.141622]  dump_stack+0x10/0x16", "[    3.141626]  panic+0x149/0x321",
                 "[    3.141631]  mount_block_root+0x132/0x1e9", "[    3.141636]  mount_root+0x6e/0x7d",
                 "[    3.141640]  prepare_namespace+0x13f/0x19e", "[    3.141645]  kernel_init_freeable+0x2a4/0x2d3",
                 "[    3.141650]  kernel_init+0x1b/0x150", "[    3.141655]  ret_from_fork+0x22/0x30", "[    3.141659]  </TASK>",
                 "[    3.141700] ---[ end Kernel panic - not syncing: VFS: Unable to mount root fs on unknown-block(0,0) ]---"]
        cv.create_text(10, 8, anchor="nw", text="\n".join(lines), fill="#dddddd", font=(mono, max(9, H // 60)))
    else:
        cv.configure(bg="black")
        cv.create_text(cx, H * .5, text="\n\n".join(MACKP), fill="#cccccc", justify="center", width=W * .7,
                       font=(fam("Helvetica", "Arial", "Segoe UI"), max(10, fs - 1)))
    return lambda p, t: None

def bsod():
    if C["bstyle"] != "Windows 10/11":
        return bsod_text(C["bstyle"])
    x0, y, q = W * .1, H * .6, max(3, H // 140)
    cv.create_text(x0, H * .08, anchor="nw", text=":(", fill="white", font=("Segoe UI", H // 6))
    cv.create_text(x0, H * .34, anchor="nw", width=W * .75, fill="white", font=("Segoe UI", H // 33),
                   text=T("Napotkaliśmy problem i konieczne jest ponowne uruchomienie komputera. Zbieramy informacje "
                          "o błędzie, a następnie automatycznie uruchomimy go ponownie.",
                          "Your PC ran into a problem and needs to restart. We're just collecting some error info, "
                          "and then we'll restart for you."))
    pt = cv.create_text(x0, H * .5, anchor="nw", fill="white", font=("Segoe UI", H // 33), text="")
    tx = x0
    if C["qr"]:
        r = random.Random(7)
        cv.create_rectangle(x0, y, x0 + 25 * q, y + 25 * q, fill="white", width=0)
        for i in range(25):
            for j in range(25):
                if not ((i < 8 and j < 8) or (i > 16 and j < 8) or (i < 8 and j > 16)) and r.random() < .5:
                    cv.create_rectangle(x0 + i * q, y + j * q, x0 + (i + 1) * q, y + (j + 1) * q, fill="black", width=0)
        for ox, oy in ((0, 0), (18, 0), (0, 18)):
            for sz, col in ((7, "black"), (5, "white"), (3, "black")):
                o = (7 - sz) // 2
                cv.create_rectangle(x0 + (ox + o) * q, y + (oy + o) * q, x0 + (ox + o + sz) * q,
                                    y + (oy + o + sz) * q, fill=col, width=0)
        tx = x0 + 25 * q + 25
    cv.create_text(tx, y, anchor="nw", width=W * .6, fill="white", font=("Segoe UI", H // 70 + 2),
                   text=T("Więcej informacji o tym problemie i możliwych poprawkach: https://www.windows.com/stopcode"
                          "\n\nJeśli kontaktujesz się z pomocą techniczną, podaj jej te informacje:\nKod zatrzymania: ",
                          "For more information about this issue and possible fixes, visit https://www.windows.com/stopcode"
                          "\n\nIf you call a support person, give them this info:\nStop code: ") + C["code"])
    def u(p, t):
        cv.itemconfig(pt, text=T("{n}% ukończono", "{n}% complete").format(n=pc(p)) if C["percent"] else "")
    return u

FDLL = ("vcruntime140 msvcp140 msvcp140_1 concrt140 ucrtbase libcrypto-3-x64 libssl-3-x64 sqlite3 zlib1 libffi-8 python3 tcl86t tk86t "
        "d3dcompiler_47 libEGL libGLESv2 SDL2 openal32 avcodec-60 avformat-60 avutil-58 swscale-7 freetype libpng16 steam_api64 "
        "UnityPlayer mono-2.0-bdwgc api-ms-win-core-file-l1-1-0 api-ms-win-crt-runtime-l1-1-0 api-ms-win-crt-stdio-l1-1-0 msvcrt "
        "libgcc_s_seh-1 libstdc++-6 libwinpthread-1 Qt5Core Qt5Gui Qt5Widgets").split()
FAST = ("assets\\textures\\ground.png assets\\textures\\sky.png assets\\sounds\\click.wav assets\\sounds\\music01.ogg "
        "assets\\fonts\\roboto.ttf assets\\icons\\app.ico assets\\ui\\button.png assets\\ui\\logo.png data\\config.json "
        "data\\levels.dat data\\strings_pl.json data\\strings_en.json locales\\en-US.pak locales\\pl.pak locales\\de.pak "
        "resources\\theme.css resources\\app.pak plugins\\updater.dll LICENSE.txt").split()
IMG = None
def mkfiles():
    own = [x.strip() for x in C["files"].splitlines() if x.strip()]
    if own:
        return own
    r, seen = random.Random(7), set()
    out = [(C["app"].strip() or "App").replace(" ", "") + ".exe"]
    for i in range(1, int(C["fcount"])):
        if r.random() * 100 < int(C["dllshare"]):
            b = r.choice(FDLL)
            nm = b + ".dll"
            if nm in seen:
                nm = r.choice(["plugin_%03d.dll", "module%d.dll", "codec_%03d.dll", "lib_ext_%d.dll"]) % i
        else:
            a, _, e = r.choice(FAST).rpartition(".")
            nm = f"{a}.{e}"
            if nm in seen:
                nm = r.choice(["assets\\textures\\tex_%04d.png", "assets\\sounds\\sfx_%03d.wav", "data\\level_%03d.dat",
                               "assets\\models\\mesh_%03d.bin", "resources\\img_%04d.png"]) % i
        seen.add(nm)
        out.append(nm)
    return out

def appwin():
    global IMG
    app = C["app"].strip() or "App"
    root.title(T("Instalator — {app}", "Setup - {app}").format(app=app))
    IMG = None
    if C.get("imgdata"):
        IMG = tk.PhotoImage(master=root, data=C["imgdata"])
        IMG = IMG.subsample(max(1, -(-IMG.width() // 64), -(-IMG.height() // 64)))
    F, AC, st, FGC = fam("Segoe UI", "Tahoma"), C["o_accent"], AST, C["o_fg"] or "black"
    verb, desc, fl = {"Pobieranie aplikacji": ("Pobieranie", "Proszę czekać, trwa pobieranie programu {app}.", "Pobieranie: {f}"),
                      "Odinstalowywanie aplikacji": ("Odinstalowywanie", "Proszę czekać, trwa usuwanie programu {app} z komputera.", "Usuwanie: {f}"),
                      "Aktualizacja": ("Aktualizowanie", "Proszę czekać, trwa aktualizowanie programu {app}.", "Aktualizowanie: {f}")}[kind]
    title, sub, fline = TT(T(verb, verb)), T(desc, desc).format(app=app), T(fl, fl)
    vline = T("Wersja {v}", "Wersja {v}").format(v=C["appver"])
    dl, size, files, note = kind.startswith("Pobier"), float(C["size"]), mkfiles(), C["message"].strip()
    nf = len(files)
    s1 = pt = mb = None
    def ico(x, y, sz):
        if IMG:
            cv.create_image(x + sz // 2, y + sz // 2, image=IMG)
        else:
            rrect(x, y, x + sz, y + sz, sz // 5, AC or "#1565c0")
            cv.create_text(x + sz // 2, y + sz // 2, text=app[0].upper(), fill="white", font=(F, int(sz * .45), "bold"))
    def btn(x, y, w, h, text, dis=False):
        cv.create_rectangle(x, y, x + w, y + h, fill="#e1e1e1", outline="#adadad")
        cv.create_text(x + w / 2, y + h / 2, text=text, fill="#8a8a8a" if dis else "black", font=(F, FS(9)))
    def bar(x, y, w, h, track="white", border="#bcbcbc", fill="#06b025"):
        cv.create_rectangle(x, y, x + w, y + h, fill=track, outline=border)
        f = cv.create_rectangle(x + 1, y + 1, x + 1, y + h - 1, fill=AC or fill, width=0)
        return lambda p: cv.coords(f, x + 1, y + 1, x + 1 + (w - 2) * p, y + h - 1)
    def txt(x, y, a="nw", fill=None, size=9, bold=False, wd=0):
        return cv.create_text(x, y, anchor=a, text="", fill=fill or FGC, width=wd, font=(F, FS(size), "bold" if bold else "normal"))
    BAR, EX = (lambda p: None), (lambda p, t: None)
    if st in ("Inno Setup", "NSIS") or st.startswith("Windows Installer"):
        cv.configure(bg=C["o_bg"] or "#f0f0f0")
        cv.create_rectangle(0, 0, W, 58, fill="white", width=0)
        cv.create_line(0, 58, W, 58, fill="#a0a0a0")
        cv.create_line(0, H - 47, W, H - 47, fill="#a0a0a0")
        cv.create_text(14, 12, anchor="nw", text=f"{title} {app}" if st.startswith("Windows") else title, fill="black", font=(F, FS(9), "bold"))
        cv.create_text(28, 32, anchor="nw", text=sub, fill="black", font=(F, FS(9)), width=W - 110)
        ico(W - 62, 5, 48)
        btn(W - 89, H - 36, 75, 23, T("Anuluj", "Anuluj"))
        if st != "Inno Setup":
            btn(W - 170, H - 36, 75, 23, T("Dalej >", "Dalej >"), True)
            btn(W - 251, H - 36, 75, 23, T("< Wstecz", "< Wstecz"), True)
        if st == "Inno Setup":
            s1, pt, mb = txt(14, 76, wd=W - 90), txt(W - 14, 76, "ne"), txt(14, 128, fill="#444444")
            BAR = bar(14, 104, W - 28, 17)
            if note:
                cv.create_text(14, 160, anchor="nw", text=note, fill="#444444", font=(F, FS(9)), width=W - 28)
        elif st == "NSIS":
            cv.create_text(14, H - 23, anchor="w", text="Nullsoft Install System v3.09", fill="#7f7f7f", font=(F, FS(8)))
            s1, pt, mb = txt(14, 72, wd=W - 90), txt(W - 14, 72, "ne"), txt(135, 128, fill="#444444")
            BAR = bar(14, 96, W - 28, 16)
            btn(14, 124, 110, 23, T("Pokaż szczegóły", "Pokaż szczegóły"))
            cv.create_rectangle(14, 154, W - 14, H - 58, fill="white", outline="#828790")
            rows = max(3, (H - 58 - 154 - 8) // 13)
            lt = cv.create_text(19, 158, anchor="nw", text="", font=(F, FS(8)), width=W - 40)
            lines = []
            def EX(p, t):
                while len(lines) < int(p * nf):
                    lines.append(fline.format(f=files[len(lines)]))
                cv.itemconfig(lt, text="\n".join(lines[-rows:]))
        else:
            cv.create_text(30, 85, anchor="nw", fill="#444444", font=(F, FS(9)), width=W - 60,
                           text=f"{app}  {vline}\n{C['pub']}" + (f"\n\n{note}" if note else ""))
            s1, pt, mb = txt(30, 160, wd=W - 140), txt(W - 30, 160, "ne"), txt(30, 214, fill="#444444")
            blocks, nb_, bx, by, bw, bh = [], 40, 30, 184, W - 60, 20
            cv.create_rectangle(bx, by, bx + bw, by + bh, fill="white", outline="#828790")
            def BAR(p):
                while len(blocks) < int(p * nb_):
                    x0 = bx + 2 + len(blocks) * (bw - 4) / nb_
                    blocks.append(cv.create_rectangle(x0, by + 3, x0 + (bw - 4) / nb_ - 2, by + bh - 3, fill=AC or "#06b025", width=0))
    elif st.startswith("Nowoczesny"):
        cv.configure(bg=C["o_bg"] or "white")
        ico(40, 60, 72)
        cv.create_text(140, 60, anchor="nw", text=f"{title} {app}", fill=FGC if C["o_fg"] else "#1a1a1a", font=(F, FS(18)), width=W - 180)
        cv.create_text(140, 104, anchor="nw", text=f"{vline}  •  {C['pub']}", fill="#606060", font=(F, FS(10)))
        BAR = bar(140, 170, W - 180, 5, "#e6e6e6", "#e6e6e6", "#0067c0")
        s1, pt, mb = txt(140, 186, fill="#606060", wd=W - 260), txt(W - 40, 186, "ne", "#606060"), txt(140, 208, fill="#606060")
        if note:
            cv.create_text(140, 245, anchor="nw", text=note, fill="#606060", font=(F, FS(9)), width=W - 180)
        cv.create_rectangle(W - 130, H - 60, W - 40, H - 28, fill="#fdfdfd", outline="#c8c8c8")
        cv.create_text(W - 85, H - 44, text=T("Anuluj", "Anuluj"), fill="black", font=(F, FS(9)))
    elif st.startswith("Przeglądarka"):
        cv.configure(bg=C["o_bg"] or "white")
        arc = cv.create_arc(cx - 52, 40, cx + 52, 144, start=0, extent=100, style="arc", width=4, outline=AC or "#1a73e8")
        ico(cx - 32, 60, 64)
        cv.create_text(cx, 172, text=f"{title} {app}", fill=FGC, font=(F, FS(13), "bold"), width=W - 60)
        s1, pt, mb = txt(cx, 198, "n", "#606060", wd=W - 60), txt(cx, 222, "n", "#606060"), txt(cx, 240, "n", "#606060")
        BAR = bar(cx - 150, 262, 300, 4, "#e0e0e0", "#e0e0e0", "#1a73e8")
        cv.create_text(cx, H - 22, text=T("Anuluj", "Anuluj"), fill="#1a73e8", font=(F, FS(9)))
        def EX(p, t):
            cv.itemconfig(arc, start=(-t * 220) % 360)
    else:
        cv.configure(bg=C["o_bg"] or "#f0f0f0")
        cv.create_text(cx, 36, text=f"{app}", fill=FGC, font=(F, FS(16), "bold"))
        s1, pt, mb = txt(40, 78, wd=W - 80), txt(W - 40, 138, "ne"), txt(40, 138)
        BAR = bar(40, 106, W - 80, 22)
        if note:
            cv.create_text(40, 170, anchor="nw", text=note, fill="#444444", font=(F, FS(9)), width=W - 80)
        btn(W - 115, H - 40, 90, 26, T("Anuluj", "Anuluj"))
    def u(p, t):
        cur = files[min(nf - 1, int(p * nf))]
        if s1:
            cv.itemconfig(s1, text=T("Zakończono", "Zakończono") if p >= 1 else fline.format(f=cur))
        BAR(p)
        if pt and C["percent"]:
            cv.itemconfig(pt, text=f"{pc(p)}%")
        if mb and dl:
            cv.itemconfig(mb, text=T("Pobrano {a} MB z {b} MB", "Pobrano {a} MB z {b} MB").format(a=f"{p * size:.1f}", b=f"{size:.0f}"))
        EX(p, t)
    return u

upd = None
def setup():
    global upd
    cv.delete("all")
    cv.configure(bg=bg)
    if kind == "Fałszywy pulpit":
        f = desktop
    elif kind == "Ekran blokady":
        f = lock
    elif kind.startswith("Niebieski"):
        f = bsod
    elif APPK:
        f = appwin
    elif S in ("Windows 10", "Windows 11"):
        f = win
    elif S == "Windows XP":
        f = winxp
    elif S == "Windows 7":
        f = win7
    elif S == "Android":
        f = android
    elif S == "macOS":
        f = mac
    elif S == "Chromebook":
        f = chrome
    elif S == "Ubuntu":
        f = ubuntu
    elif S == "Linux":
        f = linux
    else:
        f = win
    upd = f()
    if C["message"].strip() and S in ("macOS", "Ubuntu", "Android", "Windows 7") and not static \
            and not APPK and not kind.startswith("Niebieski"):
        ctext(H * .78, C["message"].strip(), fs)

state = {"p": float(C["startp"]) / 100, "m": 1.0, "n": 0}
nt = max(1, int(sec * 1000 / 40))
def advance():
    s = state
    if C["realistic"]:
        if s["n"] <= 0:
            s["m"] = random.choice((0, .3, 1, 1, 1.5, 2.5))
            s["n"] = random.randint(10, 40)
        s["n"] -= 1
    s["p"] = min(1.0, s["p"] + s["m"] / nt)
    return s["p"]

t0 = time.time() + float(C["delay"])
def mkcuts():
    k = int(float(C["restarts"]))
    return [state["p"] + (1 - state["p"]) * (i + 1) / (k + 1) for i in range(k)]
cuts = mkcuts()
def resume():
    setup()
    root.after(800, tick)
def after_end():
    if C["loop"]:
        state.update(p=float(C["startp"]) / 100, m=1.0, n=0)
        cuts[:] = mkcuts()
        setup()
        root.after(1000, tick)
    elif C["autoclose"]:
        root.destroy()
def finish():
    if C["beep"]:
        root.bell()
    if C["reboot"]:
        cv.delete("all")
        cv.configure(bg="black")
        root.after(3000, after_end)
    else:
        root.after(int(float(C["closeafter"]) * 1000), after_end)
def tick():
    try:
        t = time.time() - t0
        if static:
            upd(0, t)
            if sec > 0 and t >= sec:
                root.destroy()
                return
            root.after(250, tick)
            return
        p = advance()
        upd(p, t)
        if cuts and cuts[0] <= p < 1.0:
            cuts.pop(0)
            cv.delete("all")
            cv.configure(bg="black")
            root.after(3500, resume)
            return
        if p >= 1.0:
            finish()
        else:
            root.after(40, tick)
    except tk.TclError:
        pass
setup()
root.after(int(float(C["delay"]) * 1000), tick)
if not PREVIEW:
    root.mainloop()
'''

def load():
    d = {"history": [], "seconds": 30, "folder": os.path.expanduser("~"),
         "save": True, "autoclose": True, "lang": "Polski", "exit": "Escape",
         "theme": "Inno Setup", "descs": True, "confirmexit": True, "openafter": False, "histmax": 50,
         "deffmt": "Pytaj za każdym razem", "astyle": "Inno Setup"}
    try:
        with open(DATA, encoding="utf-8") as f:
            d.update(json.load(f))
    except (OSError, ValueError):
        pass
    return d

class App(tk.Tk):
    def __init__(self):
        try:
            import ctypes
            ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID("LoadingCreate.Kreator")
        except Exception:
            pass
        super().__init__()
        self.title("Kreator - LoadingCreate")
        self.geometry("560x620")
        self.resizable(False, False)
        self.data = load()
        try:
            self.iconbitmap(ICON)
            self.iconbitmap(default=ICON)
        except tk.TclError:
            pass
        try:
            self.iconphoto(True, tk.PhotoImage(data=ICONPNG))
        except tk.TclError:
            pass
        self.busy = False
        self.protocol("WM_DELETE_WINDOW", self.quit_app)
        self.menu()

    def store(self):
        with open(DATA, "w", encoding="utf-8") as f:
            json.dump(self.data, f, ensure_ascii=False)

    def quit_app(self):
        if not self.data["confirmexit"] or messagebox.askyesno("Zamknij", "Czy na pewno zamknąć LoadingCreate?"):
            self.destroy()

    def tdict(self):
        return THEMES.get(self.data.get("theme"), THEMES["Inno Setup"])

    def theme(self):
        t = self.tdict()
        st = ttk.Style(self)
        try:
            st.theme_use(t["ttk"] if t["ttk"] in st.theme_names() else "clam")
        except tk.TclError:
            pass
        bg, fg = t["bg"], t["fg"]
        if st.theme_use() != "vista":
            st.configure(".", background=bg, foreground=fg, fieldbackground=t["ebg"], bordercolor="#a0a0a0")
            st.configure("TButton", background=t["btn"], foreground=fg, padding=4)
            st.map("TButton", background=[("active", t["acc"]), ("disabled", bg)], foreground=[("active", "white")])
            st.configure("TEntry", fieldbackground=t["ebg"], foreground=fg)
            st.configure("TCombobox", fieldbackground=t["ebg"], foreground=fg, background=t["btn"])
            st.map("TCombobox", fieldbackground=[("readonly", t["ebg"])], foreground=[("readonly", fg)])
            st.configure("TNotebook", background=bg)
            st.configure("TNotebook.Tab", background=t["btn"], foreground=fg, padding=(10, 4))
            st.map("TNotebook.Tab", background=[("selected", bg)])
        self.option_add("*TCombobox*Listbox.background", t["ebg"])
        self.option_add("*TCombobox*Listbox.foreground", fg)
        self.configure(bg=bg)
        return t

    def page(self, title, desc, buttons, side=False):
        t = self.theme()
        for w in self.winfo_children():
            w.destroy()
        foot = ttk.Frame(self, padding=10)
        foot.pack(side="bottom", fill="x")
        for text, cmd in reversed(buttons):
            ttk.Button(foot, text=text, command=cmd).pack(side="right", padx=4)
        if t["foot"]:
            ttk.Label(foot, text=t["foot"], foreground="#7f7f7f").pack(side="left")
        ttk.Separator(self).pack(side="bottom", fill="x")
        side = side and bool(t["side"])
        if side:
            left = tk.Canvas(self, width=164, bg=t["side"], highlightthickness=0)
            left.pack(side="left", fill="y")
            for i in range(60):
                left.create_rectangle(0, i * 11, 164, i * 11 + 11, fill=blend(t["side"], "#000000", i / 120), width=0)
            left.create_text(82, 90, text="💿", font=("Segoe UI Emoji", 40), fill="white")
            left.create_text(82, 170, text="LoadingCreate", font=("Segoe UI", 13, "bold"), fill="white")
        else:
            head = tk.Frame(self, bg=t["hbg"], height=t["hh"])
            head.pack(fill="x")
            head.pack_propagate(False)
            if t["icon"]:
                tk.Label(head, text=t["icon"], bg=t["hbg"], font=("Segoe UI Emoji", 26)).pack(side="right", padx=15)
            tk.Label(head, text=title, bg=t["hbg"], fg=t["hfg"], font=("Segoe UI", 10, "bold")).pack(anchor="w", padx=18, pady=(12, 0))
            tk.Label(head, text=desc, bg=t["hbg"], fg=t["hfg"]).pack(anchor="w", padx=34)
            ttk.Separator(self).pack(fill="x")
        body = ttk.Frame(self, padding=(30, 10))
        body.pack(fill="both", expand=True)
        if side:
            ttk.Label(body, text=title, font=("Segoe UI", 13, "bold")).pack(anchor="w", pady=(10, 2))
            ttk.Label(body, text=desc, wraplength=330).pack(anchor="w")
        return body

    def note(self, parent, text):
        if self.data["descs"] and text:
            ttk.Label(parent, text=text, foreground=self.tdict()["sub"], wraplength=490).pack(anchor="w")

    def row2(self, parent, a, b=None):
        r = ttk.Frame(parent)
        r.pack(fill="x", pady=(6, 0))
        for i, item in enumerate((a, b)):
            if item:
                f = ttk.Frame(r)
                f.pack(side="left", fill="x", expand=True, padx=(0, 8 if i == 0 else 0))
                ttk.Label(f, text=item[0]).pack(anchor="w")
                ttk.Entry(f, textvariable=item[1]).pack(fill="x")

    def field(self, parent, text, var, desc, values=None):
        ttk.Label(parent, text=text).pack(anchor="w", pady=(6, 0))
        if values:
            w = ttk.Combobox(parent, textvariable=var, values=values, state="readonly")
        else:
            w = ttk.Entry(parent, textvariable=var)
        w.pack(fill="x")
        self.note(parent, desc)
        return w

    def check(self, parent, text, var):
        ttk.Checkbutton(parent, text=text, variable=var).pack(anchor="w")

    def menu(self):
        b = self.page("Witamy w kreatorze LoadingCreate", "Wybierz, co chcesz zrobić.",
                      [("Zamknij Aplikację", self.quit_app)], side=True)
        for text, desc, cmd in [
                ("Utwórz nowy", "Zaprojektuj nowy ekran ładowania.", self.new),
                ("Pobierz ostatnie", "Historia i ponowne tworzenie szablonów.", self.history),
                ("Ustawienia", "Domyślny czas, folder zapisu i historia.", self.settings)]:
            ttk.Button(b, text=text, command=cmd).pack(fill="x", pady=(18, 3), ipady=6)
            self.note(b, desc)

    def defaults(self):
        return {"name": "Loading1", "type": TYPES[0], "app": "Moja Aplikacja", "message": "",
                "seconds": self.data["seconds"], "target": "System", "system": "Windows 10",
                "full": True, "spinner": True, "bar": False, "percent": True,
                "bg": "#202060", "fg": "#ffffff", "title": "Mój System",
                "window": "Ładowanie", "head": "Mój ekran", "sub": "Proszę czekać...", "stages": "",
                "end": "Gotowe!", "font": "Segoe UI", "headsize": 26, "image": "", "trough": "#555555",
                "barcolor": "#00c853", "spincolor": "#00b0ff", "w": 700, "h": 500, "pos": 50,
                "spinsize": 60, "thick": 5, "speed": 10, "barw": 420, "barh": 14,
                "lang": self.data["lang"], "exit": self.data["exit"], "delay": "0", "cursor": True, "top": True,
                "loop": False, "realistic": True, "reboot": False, "action": "Uruchamianie", "code": CODES[0],
                "qr": True, "icons": "Kosz,Ten komputer,Przeglądarka,Dokumenty", "clock": True, "size": 120.0, "restarts": "0", "startp": "0",
                "astyle": self.data["astyle"], "bstyle": BSTYLES[0], "appver": "1.0", "pub": "Moja Firma",
                "o_bg": "", "o_fg": "", "o_accent": "", "o_font": "", "o_scale": 100, "o_title": "", "logo": True,
                "o_spin": 100, "o_bar": 100, "noclose": False, "dblclick": False, "beep": False, "closeafter": "2",
                "fcount": 150, "dllshare": 55, "files": ""}

    def new(self, cfg=None):
        self.cfg = cfg or self.defaults()
        name = tk.StringVar(value=self.cfg["name"])
        kind = tk.StringVar(value=self.cfg["type"])
        def nxt():
            old = self.cfg["type"]
            self.cfg.update(name=name.get().strip() or "Loading1", type=kind.get())
            if kind.get() == "Custom" and old != "Custom":
                self.cfg["bar"] = True
            if kind.get() != old:
                self.cfg["cursor"] = kind.get() not in APPKINDS
            self.custom() if kind.get() == "Custom" else self.options()
        b = self.page("Nowy ekran", "Podaj nazwę i typ.", [("Dalej >", nxt), ("Anuluj", self.menu)])
        self.field(b, "Nazwa:", name, "Nazwa szablonu i zapisywanego pliku (domyślnie Loading1).")
        w = self.field(b, "Typ:", kind, "", TYPES)
        d = ttk.Label(b, foreground="#666", wraplength=490, text=DESC[kind.get()])
        d.pack(anchor="w")
        w.bind("<<ComboboxSelected>>", lambda e: d.config(text=DESC[kind.get()]))

    def options(self):
        c = self.cfg
        v = {k: (tk.BooleanVar if isinstance(x, bool) else tk.StringVar)(value=x) for k, x in c.items()}
        def read():
            for k, var in v.items():
                c[k] = var.get()
        def valid():
            read()
            try:
                self.fixnums(c)
                self.code()
                return True
            except (ValueError, AssertionError, OSError):
                messagebox.showerror("Błąd", "Sprawdź liczby i kolory (#rrggbb): czas, opóźnienie, rozmiary, procenty.")
        def create():
            if valid():
                self.choose()
        def preview():
            if valid():
                self.run_preview()
        def back():
            read()
            self.new(c)
        b = self.page(c["type"], "Ustaw wygląd i czas. Esc zamyka gotowy ekran.",
                      [("< Powrót", back), ("Podgląd", preview), ("Stwórz", create), ("Anuluj", self.menu)])
        update = c["type"] == "Aktualizacja"
        if update:
            def switch(*_):
                read()
                self.options()
            row = ttk.Frame(b)
            row.pack(anchor="w")
            ttk.Label(row, text="Aktualizuj:").pack(side="left")
            for t in ("System", "Aplikacja"):
                ttk.Radiobutton(row, text=t, value=t, variable=v["target"], command=switch).pack(side="left", padx=6)
        system = c["type"].startswith("Instalacja") or (update and c["target"] == "System")
        appk = c["type"] in APPKINDS or (update and c["target"] == "Aplikacja")
        if not appk:
            self.field(b, "Czas (sekundy):", v["seconds"], "Jak długo trwa ładowanie (0 = bez limitu dla pulpitu i blokady).")
        if c["type"] in NEW:
            self.newopts(b, v)
        elif system:
            box = self.field(b, "System:", v["system"], "Styl ekranu. Custom to własny projekt.", SYSTEMS)
            def changed(_):
                read()
                c["spinner"], c["bar"], c["percent"] = SYSDEF.get(c["system"], (True, True, True))
                self.options()
            box.bind("<<ComboboxSelected>>", changed)
            if c["system"] == "Custom":
                ttk.Button(b, text="Otwórz edytor", command=self.editor).pack(anchor="w", pady=3)
            row = ttk.Frame(b)
            row.pack(anchor="w", pady=4)
            ttk.Radiobutton(row, text="Pełny ekran", value=True, variable=v["full"]).pack(side="left")
            ttk.Radiobutton(row, text="Normalna aplikacja", value=False, variable=v["full"]).pack(side="left", padx=10)
            self.check(b, "Kółko ładowania", v["spinner"])
            self.check(b, "Pasek postępu", v["bar"])
            self.check(b, "Procent widoczny (odznacz, aby ukryć)", v["percent"])
        else:
            self.row2(b, ("Czas (sekundy):", v["seconds"]), ("Rozmiar pliku (MB):", v["size"]) if c["type"].startswith("Pobier") else None)
            self.field(b, "Styl okna:", v["astyle"], "Wygląd okna instalatora, np. prawdziwy Inno Setup lub NSIS (lista plików z .dll i assets: Szczegóły).", ASTYLES)
            self.row2(b, ("Nazwa aplikacji:", v["app"]), ("Wersja:", v["appver"]))
            self.row2(b, ("Wydawca:", v["pub"]), ("Komunikat (opcjonalny):", v["message"]))
        if c["type"] not in NEW and not appk:
            self.field(b, "Komunikat (opcjonalny):", v["message"], "Dodatkowy tekst pod postępem lub w stopce.")
        fr = ttk.Frame(b)
        fr.pack(anchor="w", pady=8)
        ttk.Button(fr, text="Szczegóły...", command=lambda: self.details(v)).pack(side="left")
        ttk.Button(fr, text="Zaawansowane...", command=lambda: self.advanced(v)).pack(side="left", padx=6)

    def custom(self):
        c = self.cfg
        v = {k: (tk.BooleanVar if isinstance(x, bool) else tk.StringVar)(value=x) for k, x in c.items()}
        def read():
            for k, var in v.items():
                c[k] = var.get()
            c["stages"] = stages.get("1.0", "end").strip()
        def valid():
            read()
            try:
                self.fixnums(c)
                for k, lo, hi in (("headsize", 8, 90), ("w", 300, 3000), ("h", 200, 2000), ("pos", 0, 100),
                                  ("spinsize", 20, 300), ("thick", 1, 40), ("speed", 1, 60),
                                  ("barw", 50, 2000), ("barh", 2, 100)):
                    c[k] = int(c[k])
                    assert lo <= c[k] <= hi
                self.code()
                return True
            except (ValueError, AssertionError, OSError):
                messagebox.showerror("Błąd", "Sprawdź liczby (czas, rozmiary, pozycja) i plik obrazka.")
        def preview():
            if valid():
                self.run_preview()
        def back():
            read()
            self.new(c)
        b = self.page("Custom", "Dostosuj każdy szczegół. Esc zamyka ekran i podgląd.",
                      [("< Powrót", back), ("Podgląd", preview),
                       ("Stwórz", lambda: valid() and self.choose()), ("Anuluj", self.menu)])
        tabs = ttk.Notebook(b)
        tabs.pack(fill="both", expand=True)
        def tab(name, desc):
            f = ttk.Frame(tabs, padding=10)
            tabs.add(f, text=name)
            self.note(f, desc)
            return f
        def row(f, text, key):
            r = ttk.Frame(f)
            r.pack(fill="x", pady=2)
            ttk.Label(r, text=text, width=24).pack(side="left")
            ttk.Entry(r, textvariable=v[key]).pack(side="left", fill="x", expand=True)
            return r
        t = tab("Teksty", "Napisy widoczne na ekranie.")
        for text, key in (("Tytuł okna", "window"), ("Nagłówek", "head"), ("Opis", "sub"),
                          ("Komunikat (opcjonalny)", "message"), ("Tekst końcowy", "end")):
            row(t, text, key)
        self.note(t, "Etapy: jeden w linii, zastępują opis w trakcie ładowania.")
        stages = tk.Text(t, height=5, width=40)
        stages.insert("1.0", c["stages"])
        stages.pack(fill="x")
        t = tab("Wygląd", "Kolory (przycisk ... otwiera paletę), czcionka i obrazek PNG/GIF.")
        for text, key in (("Tło", "bg"), ("Tekst", "fg"), ("Pasek", "barcolor"),
                          ("Tło paska", "trough"), ("Kółko", "spincolor")):
            r = row(t, text, key)
            def pick(key=key):
                color = colorchooser.askcolor(v[key].get())[1]
                if color:
                    v[key].set(color)
            ttk.Button(r, text="...", width=3, command=pick).pack(side="left")
        row(t, "Czcionka", "font")
        row(t, "Rozmiar nagłówka", "headsize")
        r = row(t, "Obrazek / logo", "image")
        ttk.Button(r, text="...", width=3, command=lambda: v["image"].set(
            filedialog.askopenfilename(filetypes=[("Obrazy", "*.png *.gif")]) or v["image"].get())).pack(side="left")
        t = tab("Elementy", "Co pokazać i jak duże ma być.")
        for text, key in (("Kółko ładowania", "spinner"), ("Pasek postępu", "bar"), ("Procent", "percent")):
            self.check(t, text, v[key])
        for text, key in (("Rozmiar kółka", "spinsize"), ("Grubość kółka", "thick"), ("Szybkość kółka", "speed"),
                          ("Szerokość paska", "barw"), ("Wysokość paska", "barh")):
            row(t, text, key)
        t = tab("Okno", "Czas, rozmiar i położenie.")
        row(t, "Czas (sekundy)", "seconds")
        self.check(t, "Pełny ekran", v["full"])
        for text, key in (("Szerokość okna", "w"), ("Wysokość okna", "h"), ("Pozycja w pionie (0-100)", "pos")):
            row(t, text, key)
        ttk.Button(t, text="Zaawansowane...", command=lambda: self.advanced(v)).pack(anchor="w", pady=8)

    def fixnums(self, c):
        def num(k, lo, hi):
            c[k] = float(str(c[k]).replace(",", "."))
            assert lo <= c[k] <= hi
        num("seconds", 0, 86400)
        num("delay", 0, 3600)
        num("size", .1, 1e6)
        num("closeafter", 0, 3600)
        for k, lo, hi in (("restarts", 0, 10), ("startp", 0, 99), ("o_scale", 30, 300), ("o_spin", 30, 300),
                          ("o_bar", 30, 300), ("fcount", 1, 2000), ("dllshare", 0, 100)):
            c[k] = int(float(str(c[k])))
            assert lo <= c[k] <= hi
        for k in ("o_bg", "o_fg", "o_accent"):
            assert c[k] == "" or re.fullmatch(r"#[0-9a-fA-F]{6}", c[k])

    def run_preview(self):
        try:
            exec(self.code(), {"PREVIEW": True})
        except Exception:
            messagebox.showerror("Błąd podglądu", traceback.format_exc()[-900:])

    def newopts(self, b, v):
        t = self.cfg["type"]
        if t.startswith("Niebieski"):
            self.field(b, "Styl ekranu:", v["bstyle"], "Windows 10/11, klasyczny Windows, Linux lub macOS.", BSTYLES)
            self.field(b, "Kod zatrzymania:", v["code"], "Kod błędu widoczny na ekranie.", CODES)
            self.check(b, "Kod QR", v["qr"])
            self.check(b, "Procent widoczny", v["percent"])
        else:
            if t.startswith("Uruch"):
                self.field(b, "Czynność:", v["action"], "Co pokazuje ekran.", ["Uruchamianie", "Zamykanie", "Ponowne uruchamianie"])
                self.field(b, "System:", v["system"], "Wygląd systemu.", SYSTEMS[:-1])
            else:
                self.field(b, "System:", v["system"], "Wygląd paska, dokowania i zegara.", ["Windows 10", "Windows 11", "macOS", "Ubuntu"])
                if t == "Fałszywy pulpit":
                    self.field(b, "Ikony (po przecinku):", v["icons"], "Nazwy ikon; można je przeciągać myszą.")
                    self.check(b, "Zegar na pasku", v["clock"])
                ttk.Button(b, text="Kolor tła pulpitu...", command=lambda: v["bg"].set(
                    colorchooser.askcolor(v["bg"].get())[1] or v["bg"].get())).pack(anchor="w", pady=4)
        self.check(b, "Pełny ekran (odznacz = okno)", v["full"])

    def details(self, v):
        win = tk.Toplevel(self)
        win.title("Szczegóły")
        win.grab_set()
        keys = ("o_bg", "o_fg", "o_accent", "o_font", "o_scale", "o_title", "logo", "o_spin", "o_bar", "image", "fcount", "dllshare")
        w = {k: (tk.BooleanVar if isinstance(v[k].get(), bool) else tk.StringVar)(value=v[k].get()) for k in keys}
        nb = ttk.Notebook(win)
        nb.pack(padx=10, pady=10)
        def tab(name, desc):
            f = ttk.Frame(nb, padding=10)
            nb.add(f, text=name)
            self.note(f, desc)
            return f
        def row(f, text, key, kind=None):
            r = ttk.Frame(f)
            r.pack(fill="x", pady=2)
            ttk.Label(r, text=text, width=28).pack(side="left")
            ttk.Entry(r, textvariable=w[key], width=24).pack(side="left")
            if kind == "color":
                ttk.Button(r, text="...", width=3, command=lambda: w[key].set(
                    colorchooser.askcolor(w[key].get() or "#808080")[1] or w[key].get())).pack(side="left")
                ttk.Button(r, text="x", width=2, command=lambda: w[key].set("")).pack(side="left")
            if kind == "file":
                ttk.Button(r, text="...", width=3, command=lambda: w[key].set(filedialog.askopenfilename(
                    filetypes=[("Obrazy", "*.png *.gif")]) or w[key].get())).pack(side="left")
        t = tab("Kolory i czcionka", "Puste pole = domyślne dla wybranego systemu lub stylu. Dotyczy ekranów systemowych i okien instalatorów.")
        row(t, "Kolor tła", "o_bg", "color")
        row(t, "Kolor tekstu", "o_fg", "color")
        row(t, "Kolor akcentu (pasek, kółko)", "o_accent", "color")
        row(t, "Czcionka (nazwa)", "o_font")
        row(t, "Rozmiar tekstu (%)", "o_scale")
        t = tab("Teksty", "Własny nagłówek zastępuje główny napis. Stopkę i komunikat ustawiasz w polu Komunikat.")
        row(t, "Własny nagłówek", "o_title")
        t = tab("Elementy", "Logo, rozmiar kółka i paska oraz ikona aplikacji (PNG/GIF) w oknach instalatorów.")
        ttk.Checkbutton(t, text="Pokaż logo systemu", variable=w["logo"]).pack(anchor="w")
        row(t, "Rozmiar kółka (%)", "o_spin")
        row(t, "Szerokość paska (%)", "o_bar")
        row(t, "Ikona aplikacji (PNG/GIF)", "image", "file")
        t = tab("Pliki", "Lista plików pokazywana w oknach instalatorów (assets i .dll).")
        row(t, "Liczba plików", "fcount")
        row(t, "Udział plików .dll (%)", "dllshare")
        self.note(t, "Własna lista (jedna nazwa w linii; puste = losowa lista .dll i assets):")
        txt = tk.Text(t, height=6, width=52)
        txt.insert("1.0", v["files"].get())
        txt.pack()
        def ok():
            for k in w:
                v[k].set(w[k].get())
            v["files"].set(txt.get("1.0", "end").strip())
            win.destroy()
        ttk.Button(win, text="OK", command=ok).pack(pady=(0, 10))

    def advanced(self, v):
        win = tk.Toplevel(self)
        win.title("Zaawansowane")
        win.grab_set()
        f = ttk.Frame(win, padding=15)
        f.pack()
        w = {k: (tk.BooleanVar if isinstance(v[k].get(), bool) else tk.StringVar)(value=v[k].get())
             for k in ("lang", "exit", "delay", "cursor", "top", "loop", "realistic", "reboot", "restarts", "startp", "noclose", "dblclick", "beep", "closeafter")}
        for key, text, vals in (("lang", "Język ekranu:", LANGS),
                                ("exit", "Klawisz wyjścia:", EXITS), ("delay", "Opóźnienie startu (s):", None),
                                ("restarts", "Restarty w trakcie (0-10):", None),
                                ("startp", "Początkowy postęp (%):", None),
                                ("closeafter", "Zamknij po zakończeniu po (s):", None)):
            ttk.Label(f, text=text).pack(anchor="w", pady=(6, 0))
            (ttk.Combobox(f, textvariable=w[key], values=vals, state="readonly") if vals
             else ttk.Entry(f, textvariable=w[key])).pack(fill="x")
        for key, text in (("cursor", "Ukryj kursor myszy"), ("top", "Zawsze na wierzchu"),
                          ("realistic", "Realistyczne tempo (zacięcia i przyspieszenia)"),
                          ("loop", "Powtarzaj w pętli"), ("reboot", "Czarny ekran (restart) po zakończeniu"),
                          ("noclose", "Blokuj zamykanie (Alt+F4)"), ("dblclick", "Zamknij podwójnym kliknięciem"),
                          ("beep", "Sygnał dźwiękowy po zakończeniu")):
            ttk.Checkbutton(f, text=text, variable=w[key]).pack(anchor="w")
        def ok():
            for k in w:
                v[k].set(w[k].get())
            win.destroy()
        ttk.Button(f, text="OK", command=ok).pack(pady=10)

    def editor(self):
        c = self.cfg
        win = tk.Toplevel(self)
        win.title("Edytor własnego systemu")
        win.grab_set()
        title = tk.StringVar(value=c["title"])
        prev = tk.Label(win, textvariable=title, width=28, height=6, bg=c["bg"], fg=c["fg"], font=("Segoe UI", 16))
        prev.pack(padx=15, pady=10)
        ttk.Label(win, text="Nazwa systemu:").pack()
        ttk.Entry(win, textvariable=title).pack(fill="x", padx=15)
        def pick(key):
            color = colorchooser.askcolor(c[key], parent=win)[1]
            if color:
                c[key] = color
                prev.config(bg=c["bg"], fg=c["fg"])
        ttk.Button(win, text="Kolor tła", command=lambda: pick("bg")).pack(pady=3)
        ttk.Button(win, text="Kolor tekstu i kółka", command=lambda: pick("fg")).pack(pady=3)
        def ok():
            c["title"] = title.get()
            win.destroy()
        ttk.Button(win, text="Zapisz", command=ok).pack(pady=10)

    def choose(self, force=False):
        fmt = self.data["deffmt"]
        if not force and fmt == ".py":
            return self.save_py()
        if not force and fmt == ".exe":
            return self.save_exe()
        b = self.page("Format pliku", "Zapisać jako .py czy .exe?",
                      [("< Powrót", self.custom if self.cfg["type"] == "Custom" else self.options), ("Anuluj", self.menu)])
        ttk.Button(b, text=".py (kod Pythona)", command=self.save_py).pack(fill="x", pady=(30, 3), ipady=6)
        self.note(b, "Plik z kodem; do uruchomienia potrzebny jest Python.")
        ttk.Button(b, text=".exe (program Windows)", command=self.save_exe).pack(fill="x", pady=(20, 3), ipady=6)
        self.note(b, "Kompilacja PyInstallerem (pobierany automatycznie). Wymaga Pythona i internetu.")

    def code(self):
        cfg = dict(self.cfg, autoclose=self.data["autoclose"])
        if cfg["image"]:
            with open(cfg["image"], "rb") as f:
                cfg["imgdata"] = base64.b64encode(f.read()).decode()
        return f"CFG = {cfg!r}\n" + self.player()

    def player(self):
        c = self.cfg
        t = c["type"]
        sysish = t == "Instalacja systemu operacyjnego" or (t == "Aktualizacja" and c["target"] == "System")
        appk = t in APPKINDS or (t == "Aktualizacja" and c["target"] == "Aplikacja")
        new = t in NEW or appk or (sysish and c["system"] != "Custom")
        return (PLAYER2 if new else PLAYER).replace("#COMMON", COMMON)

    def filename(self):
        return re.sub(r'[\\/:*?"<>|]', "_", self.cfg["name"])

    def ask(self, ext):
        return filedialog.asksaveasfilename(initialdir=self.data["folder"], initialfile=self.filename() + ext,
                                            defaultextension=ext, filetypes=[(ext, "*" + ext)])

    def done(self, path):
        if self.data["save"]:
            self.data["history"].insert(0, dict(self.cfg))
            del self.data["history"][int(self.data["histmax"]):]
            self.store()
        messagebox.showinfo("Gotowe", "Zapisano:\n" + path)
        if self.data["openafter"]:
            try:
                os.startfile(os.path.dirname(path))
            except Exception:
                pass
        self.menu()

    def save_py(self):
        path = self.ask(".py")
        if path:
            with open(path, "w", encoding="utf-8") as f:
                f.write(self.code())
            self.done(path)

    def save_exe(self):
        python = shutil.which("py") or shutil.which("python")
        if not python:
            return messagebox.showerror("Brak Pythona", "Zainstaluj Pythona z python.org i spróbuj ponownie.")
        b = self.page("Kompilowanie", "Proszę czekać, to może potrwać kilka minut.", [])
        ttk.Label(b, text="Pobieranie PyInstallera i budowanie pliku .exe...").pack(anchor="w", pady=20)
        bar = ttk.Progressbar(b, mode="indeterminate")
        bar.pack(fill="x")
        bar.start()
        tmp = tempfile.mkdtemp()
        name = self.filename()
        with open(os.path.join(tmp, "screen.py"), "w", encoding="utf-8") as f:
            f.write(self.code())
        result = []
        def work():
            flags = getattr(subprocess, "CREATE_NO_WINDOW", 0)
            try:
                for cmd in ([python, "-m", "pip", "install", "pyinstaller"],
                            [python, "-m", "PyInstaller", "--onefile", "--noconsole", "--name=" + name]
                            + (["--icon", ICON] if os.path.exists(ICON) else []) + ["screen.py"]):
                    subprocess.run(cmd, cwd=tmp, check=True, capture_output=True, creationflags=flags)
                result.append("")
            except (OSError, subprocess.CalledProcessError) as e:
                err = getattr(e, "stderr", None)
                result.append(err.decode(errors="replace")[-800:] if err else str(e))
        def poll():
            if not result:
                return self.after(200, poll)
            path = None
            if result[0]:
                messagebox.showerror("Błąd kompilacji", result[0])
            else:
                target = self.ask(".exe")
                if target:
                    try:
                        shutil.copy(os.path.join(tmp, "dist", name + ".exe"), target)
                        path = target
                    except OSError as e:
                        messagebox.showerror("Błąd zapisu", str(e))
            shutil.rmtree(tmp, ignore_errors=True)
            self.done(path) if path else self.choose(True)
        threading.Thread(target=work, daemon=True).start()
        poll()

    def history(self):
        items = self.data["history"]
        def again():
            if lst.curselection():
                self.cfg = {**self.defaults(), **items[lst.curselection()[0]]}
                self.custom() if self.cfg["type"] == "Custom" else self.options()
        b = self.page("Pobierz ostatnie", "Wybierz szablon, aby utworzyć go ponownie.",
                      [("< Powrót", self.menu), ("Utwórz ponownie", again)])
        t = self.tdict()
        lst = tk.Listbox(b, bg=t["ebg"], fg=t["fg"], selectbackground=t["acc"])
        lst.pack(fill="both", expand=True)
        for c in items:
            lst.insert("end", f"{c['name']}  |  {c['type']}  |  {c['seconds']:g} s")
        self.note(b, f"Lista ostatnich {self.data['histmax']} utworzonych ekranów." if items else "Historia jest pusta.")

    def settings(self):
        d = self.data
        sv = {k: tk.StringVar(value=d[k]) for k in ("seconds", "folder", "lang", "exit", "astyle", "theme", "histmax", "deffmt")}
        bv = {k: tk.BooleanVar(value=d[k]) for k in ("save", "autoclose", "descs", "confirmexit", "openafter")}
        def ok():
            try:
                seconds = float(sv["seconds"].get().replace(",", "."))
                hm = int(float(sv["histmax"].get()))
                assert 0 <= seconds <= 86400 and 1 <= hm <= 500
            except (ValueError, AssertionError):
                return messagebox.showerror("Błąd", "Czas 0-86400 s, historia 1-500 wpisów.")
            d.update({k: x.get() for k, x in bv.items()})
            d.update({k: x.get() for k, x in sv.items()})
            d.update(seconds=seconds, histmax=hm)
            self.store()
            self.menu()
        def clear():
            if messagebox.askyesno("Historia", "Usunąć całą historię?"):
                d["history"] = []
                self.store()
        b = self.page("Ustawienia", "Dostosuj kreator.", [("Zapisz", ok), ("Anuluj", self.menu)])
        nb = ttk.Notebook(b)
        nb.pack(fill="both", expand=True)
        def tab(name):
            f = ttk.Frame(nb, padding=10)
            nb.add(f, text=name)
            return f
        t = tab("Ogólne")
        self.field(t, "Folder zapisu:", sv["folder"], "Tu otwiera się okno zapisu.")
        ttk.Button(t, text="Przeglądaj...", command=lambda: sv["folder"].set(
            filedialog.askdirectory() or sv["folder"].get())).pack(anchor="w")
        self.field(t, "Liczba zapisów w historii:", sv["histmax"], "Starsze są usuwane.")
        for text, k in (("Zapisuj historię tworzenia", "save"), ("Pokazuj opisy pod polami", "descs"),
                        ("Pytaj przed zamknięciem", "confirmexit"), ("Otwórz folder po zapisie", "openafter")):
            self.check(t, text, bv[k])
        ttk.Button(t, text="Wyczyść historię", command=clear).pack(anchor="w", pady=8)
        t = tab("Wygląd")
        self.field(t, "Styl kreatora:", sv["theme"], "Wygląd tego programu: Inno Setup, NSIS, Windows 11, ciemny, Windows 98, macOS. Zmiana działa po zapisaniu.", list(THEMES))
        t = tab("Domyślne")
        self.field(t, "Czas (s):", sv["seconds"], "Wstawiany w nowych ekranach.")
        self.field(t, "Język ekranów:", sv["lang"], "Dla nowych ekranów.", LANGS)
        self.field(t, "Klawisz wyjścia:", sv["exit"], "Zamyka każdy gotowy ekran.", EXITS)
        self.field(t, "Styl okna aplikacji:", sv["astyle"], "Domyślny wygląd okien pobierania i usuwania.", ASTYLES)
        self.check(t, "Zamknij ekran po zakończeniu", bv["autoclose"])
        t = tab("Eksport")
        self.field(t, "Format zapisu:", sv["deffmt"], "Pytaj za każdym razem albo zapisuj od razu jako .py lub .exe.", ["Pytaj za każdym razem", ".py", ".exe"])

if __name__ == "__main__":
    App().mainloop()
