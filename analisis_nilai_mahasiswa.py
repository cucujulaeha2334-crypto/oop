import csv
import statistics

class AnalisisNilaiMahasiswa:

    def __init__(self):
        self.data = [
            ["Nama", "Nilai"],
            ["Cucu", 85],
            ["Salsabila", 75],
            ["kila", 90],
            ["Cut", 65],
            ["Aril", 80]
        ]

        self.nilai = []
        self.nama = []

    # Membuat dataset CSV
    def buat_dataset(self):
        with open("nilai.csv", "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerows(self.data)

    # Membaca dataset CSV
    def baca_dataset(self):
        self.nilai = []
        self.nama = []

        with open("nilai.csv", "r") as file:
            reader = csv.DictReader(file)

            for row in reader:
                self.nama.append(row["Nama"])
                self.nilai.append(float(row["Nilai"]))

    # Menampilkan nama dan nilai mahasiswa
    def tampilkan_data(self):
        print("DAFTAR NILAI MAHASISWA")
        for nama, nilai in zip(self.nama, self.nilai):
            print(nama, ":", nilai)

    # Analisis statistik
    def analisis_statistik(self):
        print("\nANALISIS STATISTIK")
        print("Jumlah Data :", len(self.nilai))
        print("Mean        :", statistics.mean(self.nilai))
        print("Median      :", statistics.median(self.nilai))
        print("Minimum     :", min(self.nilai))
        print("Maximum     :", max(self.nilai))
        print("Variance    :", statistics.variance(self.nilai))
        print("Std Dev     :", statistics.stdev(self.nilai))

    # Visualisasi sederhana
    def visualisasi(self):
        print("\nGRAFIK NILAI MAHASISWA")

        for nama, nilai in zip(self.nama, self.nilai):
            print(nama, "|" + "#" * int(nilai / 5), nilai)


# Membuat objek
analisis = AnalisisNilaiMahasiswa()

# Menjalankan program
analisis.buat_dataset()
analisis.baca_dataset()
analisis.tampilkan_data()
analisis.analisis_statistik()
analisis.visualisasi()
