import os

def load_members(filename="members.txt"):
    """Membaca daftar nama dari file."""
    if not os.path.exists(filename):
        print(f"Error: File {filename} tidak ditemukan.")
        return []
    
    with open(filename, "r") as f:
        # Membaca setiap baris dan menghapus whitespace (enter/spasi)
        members = [line.strip() for line in f.readlines() if line.strip()]
    return members

def main():
    print("=== APLIKASI ABSENSI OTOMATIS ===")
    
    # 1. Load Data
    members = load_members()
    if not members:
        return
    
    print(f"Total Anggota: {len(members)} orang")
    print("-" * 30)
    
    # 2. Input yang tidak masuk
    print("Masukkan nama orang yang TIDAK MASUK.")
    print("Pisahkan dengan koma jika lebih dari satu (contoh: Andi, Budi).")
    print("Tekan Enter langsung jika semua hadir.")
    
    absent_input = input("Nama yang absen: ")
    
    # 3. Proses Logika
    if absent_input.strip() == "":
        absent_names = []
    else:
        # Split berdasarkan koma, lalu bersihkan spasi
        absent_names = [name.strip() for name in absent_input.split(",")]
    
    # Mencari nama yang valid (ada di daftar members) dan yang typo/salah
    valid_absent = []
    unknown_names = []
    
    # Case insensitive check (agar 'andi' tetap terdeteksi meski di list 'Andi')
    members_lower = {m.lower(): m for m in members}
    
    for name in absent_names:
        name_lower = name.lower()
        if name_lower in members_lower:
            valid_absent.append(members_lower[name_lower])
        else:
            unknown_names.append(name)
            
    # Menentukan yang hadir: Semua member dikurangi yang valid absen
    present_names = [m for m in members if m not in valid_absent]
    
    # 4. Output Laporan
    print("\n" + "=" * 30)
    print("       LAPORAN ABSENSI       ")
    print("=" * 30)
    
    if unknown_names:
        print(f"[!] Info: Nama ini tidak ditemukan di daftar: {', '.join(unknown_names)}")
        print("-" * 30)
    
    print(f"TIDAK HADIR ({len(valid_absent)}):")
    for name in valid_absent:
        print(f"- {name}")
        
    print(f"\nHADIR ({len(present_names)}):")
    for name in present_names:
        print(f"- {name}")
        
    print("=" * 30)

if __name__ == "__main__":
    main()
