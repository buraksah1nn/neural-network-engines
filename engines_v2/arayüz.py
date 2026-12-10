import tkinter as tk
import ctypes
import random
from tkinter import ttk
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

DLL_YOLU = r"C:\Users\..."
motor = ctypes.CDLL(DLL_YOLU)

# --- C++ FONKSİYON İMZALARI ---
motor.single_layer.argtypes = [
    ctypes.POINTER(ctypes.c_double), # weights
    ctypes.POINTER(ctypes.c_double), # send_class
    ctypes.POINTER(ctypes.c_int),    # gelen_sinif_no
    ctypes.c_int,                    # ornek_sayisi
    ctypes.c_int,                    # sinif_sayisi
    ctypes.c_int,                    # ozellik_sayisi (3)
    ctypes.c_double,                 # learning_const
    ctypes.c_double,                 # max_error
    ctypes.c_int                     # max_epoch
]
motor.single_layer.restype = ctypes.POINTER(ctypes.c_double)

motor.test_point.argtypes = [
    ctypes.POINTER(ctypes.c_double), # weights
    ctypes.POINTER(ctypes.c_double), # x ([math_x, math_y, 1.0])
    ctypes.c_int,                    # sinif_sayisi
    ctypes.c_int                     # ozellik_sayisi
]
motor.test_point.restype = ctypes.c_int

motor.multi_layer.argtypes = [
    ctypes.POINTER(ctypes.c_double), # ara_initial_weights
    ctypes.POINTER(ctypes.c_double), # cikis_initial_weights
    ctypes.POINTER(ctypes.c_double), # send_class
    ctypes.c_int,                    # ornek_sayisi
    ctypes.POINTER(ctypes.c_int),    # gelen_sinif_no
    ctypes.c_int,                    # ara_noron
    ctypes.c_int,                    # sinif_sayisi
    ctypes.c_double,                 # max_error
    ctypes.c_int,                    # max_epoch
    ctypes.c_double                  # learning_const
]
motor.multi_layer.restype = ctypes.POINTER(ctypes.c_double)

motor.multi_layer_test.argtypes = [
    ctypes.POINTER(ctypes.c_double), # ara_weights
    ctypes.POINTER(ctypes.c_double), # cikis_weights
    ctypes.POINTER(ctypes.c_double), # x ([math_x, math_y, 1.0])
    ctypes.c_int,                    # ara_noron
    ctypes.c_int                     # sinif_sayisi
]
motor.multi_layer_test.restype = ctypes.c_int

# --- GLOBAL HAFIZA ---
koordinatlar = []
hedefler = []
egitilmis_weights = None
egitilmis_ara_weights = None
egitilmis_cikis_weights = None
egitilmis_sinif_sayisi = 2
egitilmis_ara_noron = 3
egitilmis_ag_tipi = None

CANVAS_BOYUT = 550
MERKEZ = CANVAS_BOYUT // 2

SINIF_RENKLERI = {"1": "black", "2": "red", "3": "green", "4": "blue", "5": "purple"}
ARKA_PLAN_RENKLERI = {0: "#d6d6d6", 1: "#ffb3b3", 2: "#b3ffb3", 3: "#b3d1ff", 4: "#e6ccff"}


def matematiksel_koordinata_cevir(piksel_x, piksel_y):
    return piksel_x - MERKEZ, MERKEZ - piksel_y


def tuvale_tiklandi(event):
    x, y = event.x, event.y
    math_x, math_y = matematiksel_koordinata_cevir(x, y)

    secilen_etiket = combo_label.get()
    renk = SINIF_RENKLERI.get(secilen_etiket, "black")

    canvas.create_text(x, y, text="+", fill=renk, font=("Arial", 12, "bold"))
    koordinatlar.extend([math_x, math_y])
    hedefler.append(int(secilen_etiket))
    lbl_count.config(text=f"Samples Count: {len(hedefler)}")


def koordinat_sistemi_ciz():
    adim = 10
    for i in range(0, CANVAS_BOYUT, adim):
        canvas.create_line(i, 0, i, CANVAS_BOYUT, fill="#e0e0e0", dash=(1, 2))
        canvas.create_line(0, i, CANVAS_BOYUT, i, fill="#e0e0e0", dash=(1, 2))

    canvas.create_line(0, MERKEZ, CANVAS_BOYUT, MERKEZ, fill="black", width=2)
    canvas.create_line(MERKEZ, 0, MERKEZ, CANVAS_BOYUT, fill="black", width=2)


def sinif_sayisi_degisti(event):
    secilen_sinif_sayisi = int(combo_classes.get())
    yeni_etiketler = [str(i) for i in range(1, secilen_sinif_sayisi + 1)]
    combo_label["values"] = yeni_etiketler
    combo_label.current(0)


def ag_tipi_degisti(event=None):
    if combo_network.get() == "Tek Katman":
        entry_hidden.config(state="disabled")
    else:
        entry_hidden.config(state="normal")


def sifirla():
    global koordinatlar, hedefler, egitilmis_weights
    global egitilmis_ara_weights, egitilmis_cikis_weights, egitilmis_ag_tipi

    koordinatlar.clear()
    hedefler.clear()
    egitilmis_weights = None
    egitilmis_ara_weights = None
    egitilmis_cikis_weights = None
    egitilmis_ag_tipi = None

    canvas.delete("all")
    koordinat_sistemi_ciz()

    ax.clear()
    ax.set_title("Error Rate")
    ax.set_xlabel("Epoch")
    ax.set_ylabel("Error")
    ax.grid(True, linestyle="--", alpha=0.6)
    canvas_graph.draw()

    lbl_count.config(text="Samples Count: 0")
    lbl_status.config(text="Network is Ready :", fg="black")
    print("Sistem sıfırlandı.")


def karar_yuzeyini_boya():
    canvas.delete("arka_plan")
    adim = 10

    for px in range(0, CANVAS_BOYUT, adim):
        for py in range(0, CANVAS_BOYUT, adim):
            math_x, math_y = matematiksel_koordinata_cevir(px, py)
            c_x = (ctypes.c_double * 3)(math_x / 100.0, math_y / 100.0, 1.0)

            if egitilmis_ag_tipi == "Tek Katman":
                tahmin = motor.test_point(egitilmis_weights, c_x, egitilmis_sinif_sayisi, 3)
            else:
                tahmin = motor.multi_layer_test(
                    egitilmis_ara_weights,
                    egitilmis_cikis_weights,
                    c_x,
                    egitilmis_ara_noron,
                    egitilmis_sinif_sayisi
                )

            renk = ARKA_PLAN_RENKLERI.get(tahmin, "#ffffff")
            canvas.create_rectangle(px, py, px + adim, py + adim, fill=renk, outline="", tags="arka_plan")

    canvas.tag_lower("arka_plan")


def test_modunu_ac():
    if egitilmis_ag_tipi is None:
        print("Hata: Önce ağı eğitmelisiniz!")
        return

    karar_yuzeyini_boya()

    canvas.delete("sinir_cizgisi")
    if egitilmis_ag_tipi == "Tek Katman" and egitilmis_sinif_sayisi == 2:
        wx = egitilmis_weights[0] - egitilmis_weights[3]
        wy = egitilmis_weights[1] - egitilmis_weights[4]
        b = egitilmis_weights[2] - egitilmis_weights[5]

        if abs(wx) > abs(wy):
            if wx == 0:
                wx = 0.00001
            y1_m, y2_m = -CANVAS_BOYUT / 100.0, CANVAS_BOYUT / 100.0
            x1 = ((-b - y1_m * wy) / wx) * 100.0
            x2 = ((-b - y2_m * wy) / wx) * 100.0
            y1, y2 = -CANVAS_BOYUT, CANVAS_BOYUT
        else:
            if wy == 0:
                wy = 0.00001
            x1_m, x2_m = -CANVAS_BOYUT / 100.0, CANVAS_BOYUT / 100.0
            y1 = ((-b - x1_m * wx) / wy) * 100.0
            y2 = ((-b - x2_m * wx) / wy) * 100.0
            x1, x2 = -CANVAS_BOYUT, CANVAS_BOYUT

        canvas.create_line(
            MERKEZ + x1, MERKEZ - y1,
            MERKEZ + x2, MERKEZ - y2,
            fill="blue", width=2, tags="sinir_cizgisi"
        )

    lbl_status.config(text="Network is Ready : TESTED", fg="blue")
    print("Test tamamlandı, karar bölgeleri çizildi!")


def egitimi_baslat():
    global egitilmis_weights, egitilmis_sinif_sayisi, egitilmis_ara_noron
    global egitilmis_ara_weights, egitilmis_cikis_weights, egitilmis_ag_tipi

    toplam_veri = len(hedefler)
    if toplam_veri == 0:
        print("Hata: Ekranda hiç veri yok!")
        return

    canvas.delete("arka_plan")
    canvas.delete("sinir_cizgisi")

    sinif_sayisi = int(combo_classes.get())
    ag_tipi = combo_network.get()
    ozellik_sayisi = 3
    learning_const = 0.2
    max_error = 0.005
    max_epoch = 1000

    girdiler = []
    for i in range(0, len(koordinatlar), 2):
        girdiler.extend([koordinatlar[i] / 100.0, koordinatlar[i + 1] / 100.0, 1.0])

    sifir_tabanli_hedefler = [h - 1 for h in hedefler]
    c_inputs = (ctypes.c_double * len(girdiler))(*girdiler)
    c_labels = (ctypes.c_int * len(sifir_tabanli_hedefler))(*sifir_tabanli_hedefler)

    print(f"C++ Motoru çalışıyor ({ag_tipi})...")

    if ag_tipi == "Tek Katman":
        w_baslangic = [random.uniform(-0.5, 0.5) for _ in range(sinif_sayisi * ozellik_sayisi)]
        c_weights = (ctypes.c_double * len(w_baslangic))(*w_baslangic)

        hatalar_ptr = motor.single_layer(
            c_weights,
            c_inputs,
            c_labels,
            toplam_veri,
            sinif_sayisi,
            ozellik_sayisi,
            learning_const,
            max_error,
            max_epoch
        )
        egitilmis_weights = c_weights
        egitilmis_ag_tipi = "Tek Katman"

        print("Eğitim Tamamlandı! Güncel Ağırlıklar:")
        for a in range(sinif_sayisi):
            print(f"Sınıf {a+1}: w1={c_weights[a*3]:.4f}, w2={c_weights[a*3+1]:.4f}, b={c_weights[a*3+2]:.4f}")

    else:
        try:
            ara_noron = int(entry_hidden.get())
            if ara_noron < 1:
                raise ValueError
        except ValueError:
            print("Hata: Geçerli bir ara nöron sayısı girin (en az 1)!")
            lbl_status.config(text="Hata: Geçersiz ara nöron!", fg="red")
            return

        w_ara = [random.uniform(-0.5, 0.5) for _ in range(ara_noron * 3)]
        w_cikis = [random.uniform(-0.5, 0.5) for _ in range(sinif_sayisi * ara_noron)]
        c_ara_weights = (ctypes.c_double * len(w_ara))(*w_ara)
        c_cikis_weights = (ctypes.c_double * len(w_cikis))(*w_cikis)

        hatalar_ptr = motor.multi_layer(
            c_ara_weights,
            c_cikis_weights,
            c_inputs,
            toplam_veri,
            c_labels,
            ara_noron,
            sinif_sayisi,
            max_error,
            max_epoch,
            learning_const
        )
        egitilmis_ara_weights = c_ara_weights
        egitilmis_cikis_weights = c_cikis_weights
        egitilmis_ara_noron = ara_noron
        egitilmis_ag_tipi = "Çok Katman"
        print(f"Çok Katmanlı Eğitim Tamamlandı! (Ara Nöron: {ara_noron}, Sınıf: {sinif_sayisi})")

    egitilmis_sinif_sayisi = sinif_sayisi

    hata_gecmisi = []
    for i in range(max_epoch):
        hata = hatalar_ptr[i]
        hata_gecmisi.append(hata)
        if hata <= max_error:
            break

    ax.clear()
    ax.set_title("Error Rate")
    ax.set_xlabel("Epoch")
    ax.set_ylabel("Error")
    ax.grid(True, linestyle="--", alpha=0.6)
    ax.plot(hata_gecmisi, color="red", linewidth=2)
    canvas_graph.draw()

    lbl_status.config(text="Network is Ready : TRAINING DONE", fg="green")


# --- ANA PENCERE ---
root = tk.Tk()
root.title("Baslik")
root.geometry("1000x600")

menubar = tk.Menu(root)
file_menu = tk.Menu(menubar, tearoff=0)
file_menu.add_command(label="Read Data")
file_menu.add_command(label="Save Data")
file_menu.add_separator()
file_menu.add_command(label="Reset", command=sifirla)
file_menu.add_separator()
file_menu.add_command(label="Exit", command=root.quit)
menubar.add_cascade(label="File", menu=file_menu)

process_menu = tk.Menu(menubar, tearoff=0)
process_menu.add_command(label="Training", command=egitimi_baslat)
process_menu.add_command(label="Testing", command=test_modunu_ac)
menubar.add_cascade(label="Process", menu=process_menu)
root.config(menu=menubar)

left_frame = tk.Frame(root, width=CANVAS_BOYUT, height=CANVAS_BOYUT)
left_frame.pack(side=tk.LEFT, padx=10, pady=10)

canvas = tk.Canvas(left_frame, width=CANVAS_BOYUT, height=CANVAS_BOYUT, bg="white", cursor="crosshair")
canvas.pack()
koordinat_sistemi_ciz()
canvas.bind("<Button-1>", tuvale_tiklandi)

right_frame = tk.Frame(root, width=350)
right_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=20, pady=20)

net_frame = ttk.LabelFrame(right_frame, text="Network Architecture")
net_frame.pack(fill=tk.X, pady=5, ipadx=5, ipady=5)

combo_classes = ttk.Combobox(net_frame, values=["2", "3", "4", "5"], width=12, state="readonly")
combo_classes.current(0)
combo_classes.grid(row=0, column=0, padx=10, pady=5)
combo_classes.bind("<<ComboboxSelected>>", sinif_sayisi_degisti)

lbl_classes = tk.Label(net_frame, text="Sınıf Sayısı")
lbl_classes.grid(row=0, column=1, padx=5, pady=5, sticky="w")

combo_network = ttk.Combobox(net_frame, values=["Tek Katman", "Çok Katman"], width=12, state="readonly")
combo_network.current(0)
combo_network.grid(row=1, column=0, padx=10, pady=5)
combo_network.bind("<<ComboboxSelected>>", ag_tipi_degisti)

lbl_network = tk.Label(net_frame, text="Ağ Tipi")
lbl_network.grid(row=1, column=1, padx=5, pady=5, sticky="w")

entry_hidden = tk.Entry(net_frame, width=15)
entry_hidden.insert(0, "3")
entry_hidden.config(state="disabled")
entry_hidden.grid(row=2, column=0, padx=10, pady=5)

lbl_hidden = tk.Label(net_frame, text="Ara Nöron Sayısı")
lbl_hidden.grid(row=2, column=1, padx=5, pady=5, sticky="w")

lbl_status = tk.Label(net_frame, text="Network is Ready :")
lbl_status.grid(row=3, column=0, columnspan=2, padx=10, pady=5, sticky="w")

data_frame = ttk.LabelFrame(right_frame, text="Data Collection")
data_frame.pack(fill=tk.X, pady=5, ipadx=5, ipady=5)

combo_label = ttk.Combobox(data_frame, values=["1", "2"], width=5, state="readonly")
combo_label.current(0)
combo_label.grid(row=0, column=0, padx=10, pady=5)

lbl_sample = tk.Label(data_frame, text="Örnek Etiketi")
lbl_sample.grid(row=0, column=1, padx=5, pady=5, sticky="w")

lbl_count = tk.Label(right_frame, text="Samples Count: 0")
lbl_count.pack(anchor="w", pady=5)

graph_frame = tk.Frame(right_frame, bg="white", relief="solid", bd=1)
graph_frame.pack(pady=10, fill=tk.BOTH, expand=True)

fig = Figure(figsize=(4, 3), dpi=100, constrained_layout=True)
ax = fig.add_subplot(111)
ax.set_title("Error Rate")
ax.set_xlabel("Epoch")
ax.set_ylabel("Error")
ax.grid(True, linestyle="--", alpha=0.6)

canvas_graph = FigureCanvasTkAgg(fig, master=graph_frame)
canvas_graph.draw()
canvas_graph.get_tk_widget().pack(fill=tk.BOTH, expand=True)

root.mainloop()