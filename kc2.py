def jalankan_program():
    data_mahasiswa = []
    
    print("=== PROGRAM STATUS KEHADIRAN MAHASISWA ===")
    
    try:
        jumlah = int(input("Masukkan jumlah mahasiswa: "))
    except ValueError:
        print("Error: Harap masukkan angka untuk jumlah mahasiswa.")
        return

    for i in range(jumlah):
        print(f"\n--- Input Data Mahasiswa ke-{i+1} ---")
        nama = input("Nama       : ")
        
        # Validasi input kehadiran
        while True:
            kehadiran = input("Kehadiran (Tinggi/Rendah): ").capitalize()
            if kehadiran in ["Tinggi", "Rendah"]: break
            print("Pilihan tidak valid! Gunakan 'Tinggi' atau 'Rendah'.")

        # Validasi input tugas
        while True:
            tugas = input("Tugas (Lengkap/Tidak): ").capitalize()
            if tugas in ["Lengkap", "Tidak"]: break
            print("Pilihan tidak valid! Gunakan 'Lengkap' atau 'Tidak'.")

        data_mahasiswa.append({
            "nama": nama,
            "kehadiran": kehadiran,
            "tugas": tugas
        })

    print("\n" + "="*50)
    print(f"{'HASIL ANALISIS STATUS':^50}")
    print("="*50)

    # Variabel penghitung statistik
    counter = {"Aktif Sekali": 0, "Aktif": 0, "Tidak Aktif": 0}

    for mhs in data_mahasiswa:
        # LOGIKA DECISION TREE (Tiga Status)
        if mhs["kehadiran"] == "Tinggi":
            if mhs["tugas"] == "Lengkap":
                status = "Aktif Sekali"
                keterangan = "Mahasiswa Disiplin dan aktif"
            else:
                if mhs["tugas"]== "Tidak":
                    status = "Aktif"
                    keterangan = "Mahasiswa displin"

        if mhs["kehadiran"] =="Rendah":
            if mhs["tugas"] == "Lengkap":
                status = "Aktif"
                keterangan = "mahasiswa aktif"
            else:
                if mhs["tugas"] == "Tidak":
                    status = "Tidak Aktif"
                    keterangan = "Mahasiswa tidak aktif"
                
        # Tambahkan ke penghitung statistik
        counter[status] += 1

        # Menampilkan Output
        print(f"Nama       : {mhs['nama']}")
        print(f"Kehadiran  : {mhs['kehadiran']}")
        print(f"Tugas      : {mhs['tugas']}")
        print(f"Status     : {status}")
        print(f"Keterangan : {keterangan}")
        print("-" * 30)

    # Bagian Rekapitulasi (Fitur Tambahan)
    print(f"\nREKAP DATA AKHIR:")
    for key, value in counter.items():
        print(f"Jumlah Mahasiswa {key:<12} : {value}")
    print("="*50)

if __name__ == "__main__":
    jalankan_program()