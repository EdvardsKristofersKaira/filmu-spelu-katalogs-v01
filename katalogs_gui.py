# Filmu un spēļu katalogs v0.1 (B variants - Tkinter)
import tkinter as tk
from tkinter import messagebox
import random

katalogs = [
    {"nosaukums": "Interstellar", "tips": "Filma", "zanrs": "Sci-Fi", "vertejums": 9, "statuss": "Pabeigts"},
    {"nosaukums": "The Witcher 3", "tips": "Spēle", "zanrs": "RPG", "vertejums": 10, "statuss": "Pabeigts"},
    {"nosaukums": "Dune: Part Two", "tips": "Filma", "zanrs": "Sci-Fi", "vertejums": 0, "statuss": "Plānots"},
    {"nosaukums": "Minecraft", "tips": "Spēle", "zanrs": "Sandbox", "vertejums": 8, "statuss": "Pabeigts"}
]

rezims_visi = True

def atjaunot_sarakstu():
    global rezims_visi
    rezims_visi = True
    saraksta_logs.delete(0, tk.END)
    for ieraksts in katalogs:
        teksts = f"{ieraksts['nosaukums']} ({ieraksts['tips']}) - {ieraksts['vertejums']}/10"
        saraksta_logs.insert(tk.END, teksts)
    detalu_teksts.config(text="Izvēlies ierakstu, lai redzētu žanru un statusu")

def radit_detalas(event):
    if not rezims_visi:
        return 
    izveletais = saraksta_logs.curselection()
    if izveletais:
        indekss = izveletais[0]
        ieraksts = katalogs[indekss]
        detalu_teksts.config(
            text=f"Žanrs: {ieraksts['zanrs']} | Statuss: {ieraksts['statuss']}"
        )

def pievienot_ierakstu():
    n = ievade_nosaukums.get()
    t = tips_var.get()
    z = ievade_zanrs.get()
    s = ievade_statuss.get()

    if not n or not z:
        messagebox.showwarning("Brīdinājums", "Lūdzu, aizpildi nosaukumu un žanru!")
        return

    try:
        v = int(ievade_vertejums.get())
        if not (0 <= v <= 10):
            raise ValueError
    except ValueError:
        messagebox.showerror("Kļūda", "Vērtējumam jābūt veselam skaitlim no 0 līdz 10!")
        return

    katalogs.append({
        "nosaukums": n,
        "tips": t,
        "zanrs": z,
        "vertejums": v,
        "statuss": s
    })

    ievade_nosaukums.delete(0, tk.END)
    tips_var.set("Filma")
    ievade_zanrs.delete(0, tk.END)
    ievade_vertejums.delete(0, tk.END)
    ievade_statuss.set("Plānots")
    atjaunot_sarakstu()

def dzest_ierakstu():
    if not rezims_visi:
        messagebox.showinfo("Info", "Vispirms nospied 'Rādīt visus', lai dzēstu ierakstu!")
        return
    izveletais = saraksta_logs.curselection()
    if not izveletais:
        messagebox.showinfo("Info", "Vispirms izvēlies ierakstu no saraksta!")
        return

    indekss = izveletais[0]
    nosaukums = katalogs[indekss]["nosaukums"]
    if messagebox.askyesno("Apstiprināt", f"Vai tiešām dzēst '{nosaukums}'?"):
        katalogs.pop(indekss)
        atjaunot_sarakstu()

# Izfiltrē tikai ierakstus ar statusu "Plānots" un iesaka vienu nejaušu
def ko_skatities_sodal():
    global rezims_visi
    rezims_visi = False
    planotie = []
    for ieraksts in katalogs:
        if ieraksts["statuss"] == "Plānots":
            planotie.append(ieraksts)

    saraksta_logs.delete(0, tk.END)  # Notīra saraksta logu

    if len(planotie) == 0:
        saraksta_logs.insert(tk.END, "Nav neviena plānota ieraksta!")
        detalu_teksts.config(text="Pievieno jaunu ierakstu ar statusu 'Plānots'")
    else:
        izvele = random.choice(planotie)
        teksts = f"{izvele['nosaukums']} ({izvele['tips']}) - {izvele['zanrs']}"
        saraksta_logs.insert(tk.END, teksts)
        detalu_teksts.config(text="Lai redzētu visu katalogu, spied 'Rādīt visus'")

logs = tk.Tk()
logs.title("Filmu un spēļu katalogs v0.1")
logs.geometry("450x600")

tk.Label(logs, text="Mans katalogs").pack()

saraksta_logs = tk.Listbox(logs, width=55, height=10)
saraksta_logs.pack(pady=5)
saraksta_logs.bind("<<ListboxSelect>>", radit_detalas)

detalu_teksts = tk.Label(logs, text="Izvēlies ierakstu, lai redzētu žanru un statusu", fg="gray")
detalu_teksts.pack(pady=5)


tk.Label(logs, text="Nosaukums:").pack()
ievade_nosaukums = tk.Entry(logs)
ievade_nosaukums.pack()

tk.Label(logs, text="Tips (Filma/Spēle):").pack()
tips_var = tk.StringVar(value="Filma")   # Noklusējuma vērtība
izvelne = tk.OptionMenu(logs, tips_var, "Filma", "Spēle") # Izveido izvēles menu, kurā var izvēlēties no vērtīobām "Filma" vai "Spēle"
izvelne.pack()

tk.Label(logs, text="Žanrs:").pack()
ievade_zanrs = tk.Entry(logs)
ievade_zanrs.pack()

tk.Label(logs, text="Vērtējums (0-10):").pack()
ievade_vertejums = tk.Entry(logs)
ievade_vertejums.pack()

tk.Label(logs, text="Statuss (Pabeigts/Plānots):").pack()
ievade_statuss = tk.StringVar(value="Plānots")
izvelne_statuss = tk.OptionMenu(logs, ievade_statuss, "Pabeigts", "Plānots")
izvelne_statuss.pack()

tk.Button(logs, text="Pievienot", command=pievienot_ierakstu).pack(pady=10)

tk.Button(logs, text="Dzēst izvēlēto", command=dzest_ierakstu).pack(pady=5)

tk.Button(logs, text="Ko skatīties / spēlēt šovakar?", command=ko_skatities_sodal).pack(pady=5)  
tk.Button(logs, text="Rādīt visus", command=atjaunot_sarakstu).pack(pady=5)

atjaunot_sarakstu()
logs.mainloop()