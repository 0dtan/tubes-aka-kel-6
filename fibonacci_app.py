import time
import matplotlib.pyplot as plt

# ---------- Algoritma ----------
def fibIter(n):
    if n <= 1:
        return n
    a, b = 0, 1
    for i in range(2, n + 1):
        a, b = b, a + b
    return b


def fibRek(n):
    if n <= 1:
        return n
    return fibRek(n - 1) + fibRek(n - 2)


# ---------- Pengukuran ----------
def ukur(f, n, ulang):
    """Rata-rata waktu eksekusi f(n) dalam nanodetik."""
    mulai = time.perf_counter_ns()
    for _ in range(ulang):
        f(n)
    return (time.perf_counter_ns() - mulai) / ulang


def ulangRek(n):
    if n <= 20:
        return 100
    if n <= 30:
        return 10
    return 3


def jmlPanggil(n):
    # C(n) = 2F(n+1) - 1
    return 2 * fibIter(n + 1) - 1


# ---------- Fitur menu ----------
def bacaN(pesan):
    while True:
        try:
            n = int(input(pesan))
            if n >= 0:
                return n
        except ValueError:
            pass
        print("Input harus bilangan bulat >= 0.")


def satuAlgoritma():
    print("1. Iteratif\n2. Rekursif naif")
    p = input("Pilih algoritma: ").strip()
    n = bacaN("Masukkan n: ")
    if p == "1":
        t = ukur(fibIter, n, 1000)
        print(f"F({n}) = {fibIter(n)}")
        print(f"Waktu iteratif: {t:.0f} ns")
    elif p == "2":
        if n > 40:
            print("n > 40 bisa sangat lama di Python. Dibatalkan.")
            return
        t = ukur(fibRek, n, ulangRek(n))
        print(f"F({n}) = {fibRek(n)}")
        print(f"Waktu rekursif: {t:.0f} ns | pemanggilan: {jmlPanggil(n)}")
    else:
        print("Pilihan tidak valid.")


def parseDaftar(teks, default):
    if not teks.strip():
        return default
    try:
        return sorted(set(int(x) for x in teks.split() if int(x) >= 0))
    except ValueError:
        print("Input tidak valid, pakai default.")
        return default


def bandingkan(tampilGrafik):
    default = [1, 5, 10, 15, 20, 25, 30, 35]
    teks = input(f"Daftar n dipisah spasi (Enter = {default}): ")
    daftar = parseDaftar(teks, default)
    if max(daftar) > 40:
        print("Peringatan: n > 40 pada rekursif bisa memakan waktu sangat lama.")
        if input("Lanjut? (y/n): ").lower() != "y":
            return

    hasil = []
    print(f"\n{'n':>4} {'F(n)':>12} {'iter (ns)':>12} {'rek (ns)':>16} {'rasio':>12} {'#panggil':>14}")
    for n in daftar:
        ti = ukur(fibIter, n, 1000)
        tr = ukur(fibRek, n, ulangRek(n))
        rasio = tr / ti if ti > 0 else float("inf")
        hasil.append((n, ti, tr))
        print(f"{n:>4} {fibIter(n):>12} {ti:>12.0f} {tr:>16.0f} {rasio:>12.1f} {jmlPanggil(n):>14}")

    # rasio T(n+1)/T(n) untuk cek mendekati 1,618
    print("\nRasio T_rek(n)/T_rek(n sebelumnya):")
    for i in range(1, len(hasil)):
        n0, n1 = hasil[i - 1][0], hasil[i][0]
        if hasil[i - 1][2] > 0:
            print(f"  n={n0} -> n={n1}: {hasil[i][2] / hasil[i - 1][2]:.2f}")

    if tampilGrafik:
        gambar(hasil)


def gambar(hasil):
    ns = [h[0] for h in hasil]
    ti = [h[1] for h in hasil]
    tr = [h[2] for h in hasil]

    fig, ax = plt.subplots(1, 2, figsize=(12, 5))
    for a, skala in zip(ax, ["linear", "log"]):
        a.plot(ns, ti, marker="o", label="Iteratif")
        a.plot(ns, tr, marker="s", label="Rekursif naif")
        a.set_yscale(skala)
        a.set_xlabel("n")
        a.set_ylabel("Waktu (ns)")
        a.set_title(f"Running time (skala {skala})")
        a.grid(True, alpha=0.3)
        a.legend()
    plt.tight_layout()
    plt.savefig("grafik_fibonacci.png", dpi=150)
    print("Grafik disimpan: grafik_fibonacci.png")
    plt.show()


def grafikIterBesar():
    ns = list(range(10, 1001, 10))
    ti = [ukur(fibIter, n, 200) for n in ns]
    plt.plot(ns, ti)
    plt.xlabel("n")
    plt.ylabel("Waktu (ns)")
    plt.title("Running time iteratif (n besar)")
    plt.grid(True, alpha=0.3)
    plt.savefig("grafik_iteratif_besar.png", dpi=150)
    print("Grafik disimpan: grafik_iteratif_besar.png")
    plt.show()


# ---------- Menu utama ----------
def main():
    while True:
        print("\n=== Perbandingan Fibonacci: Iteratif vs Rekursif Naif ===")
        print("1. Hitung F(n) dengan satu algoritma")
        print("2. Bandingkan kedua algoritma (tabel)")
        print("3. Bandingkan + grafik (linear & log)")
        print("4. Grafik iteratif untuk n besar (10-1000)")
        print("0. Keluar")
        p = input("Pilih menu: ").strip()
        if p == "1":
            satuAlgoritma()
        elif p == "2":
            bandingkan(False)
        elif p == "3":
            bandingkan(True)
        elif p == "4":
            grafikIterBesar()
        elif p == "0":
            print("Selesai.")
            break
        else:
            print("Menu tidak valid.")


if __name__ == "__main__":
    main()
