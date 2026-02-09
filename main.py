import time
import random

class KingdomStats:
    """Class untuk menyimpan statistik kerajaan"""
    def __init__(self, nama_raja):
        self.nama_raja = nama_raja
        self.pasukan = 5000
        self.sumber_daya = 1000
        self.moral = 80
        self.pertahanan = 60
        self.diplomasi = 50
        self.tahun = 1850

def tampilkan_stats(kingdom):
    """Menampilkan statistik kerajaan"""
    print("\n" + "="*50)
    print(f"[KERATON YOGYAKARTA - TAHUN {kingdom.tahun}]")
    print(f"Raja: {kingdom.nama_raja}")
    print("-"*50)
    print(f"⚔️  Pasukan: {kingdom.pasukan} prajurit")
    print(f"💰 Sumber Daya: {kingdom.sumber_daya} unit")
    print(f"😊 Moral Kerajaan: {kingdom.moral}%")
    print(f"🏯 Pertahanan: {kingdom.pertahanan}%")
    print(f"🤝 Diplomasi: {kingdom.diplomasi}%")
    print("="*50 + "\n")

def intro_cerita(kingdom):
    """Pengenalan cerita"""
    print("\n╔════════════════════════════════════════════════════╗")
    print("║         KERATON YOGYAKARTA - ABAD KE-19          ║")
    print("╚════════════════════════════════════════════════════╝\n")
    
    print(f"Salam sejahtera, {kingdom.nama_raja}...")
    time.sleep(1)
    print("\nAnda telah dinobatkan sebagai Sultan Yogyakarta yang baru.")
    time.sleep(1)
    print("Kerajaan sedang menghadapi masa-masa sulit...")
    time.sleep(1)
    print("\n📜 SITUASI:")
    print("  • Kompeni Belanda mulai memperkuat posisi mereka")
    print("  • Bandara timur dipimpin oleh pemimpin pemberontak bernama Diponegoro")
    print("  • Rakyat mendesak Anda untuk mengambil tindakan tegas")
    print("  • Persediaan makanan sedang menipis\n")
    time.sleep(2)

def scene_1_rapat_dewan(kingdom):
    """Scene pertama: Rapat dengan dewan"""
    print("\n🏯 SCENE 1: RAPAT DEWAN KERAJAAN")
    print("-"*50)
    print("\nAnda mengumpulkan para menteri dan jenderal di balai keputusan.")
    time.sleep(1)
    print("\nJenderal Sentot: 'Yang Mulia, tentara musuh semakin dekat!'")
    print("Menteri Perdagangan: 'Kami butuh strategi perdagangan dengan Belanda'")
    print("Tokoh Agama: 'Rakyat berharap Anda mempimpin dengan bijak'\n")
    
    tampilkan_stats(kingdom)
    
    print("🎯 PILIHAN ANDA:\n")
    print("1️⃣  AGRESIF - Rekrut lebih banyak pasukan, siapkan serangan balik")
    print("   (Risiko: Sumber daya berkurang, tapi pertahanan meningkat)")
    print("\n2️⃣  DIPLOMATIS - Negosiasi perdamaian dengan Belanda")
    print("   (Risiko: Rakyat marah, tapi bisa hemat sumber daya)")
    print("\n3️⃣  STRATEGIS - Kumpulkan intelijen, rencanakan embung jitu")
    print("   (Risiko: Membutuhkan waktu, tapi efisien)\n")
    
    pilihan = input("Pilih (1/2/3): ").strip()
    
    if pilihan == "1":
        print("\n✅ Anda memilih jalur AGRESIF!")
        print("Raja: 'Kita akan memperkuat pasukan dan menghadapi musuh dengan kekuatan!'")
        kingdom.pasukan += 2000
        kingdom.sumber_daya -= 300
        kingdom.moral += 15
        kingdom.pertahanan += 20
        print(f"→ Pasukan bertambah 2000! Total: {kingdom.pasukan}")
        print(f"→ Sumber daya berkurang 300. Sisa: {kingdom.sumber_daya}")
        return "agresif"
    
    elif pilihan == "2":
        print("\n✅ Anda memilih jalur DIPLOMATIS!")
        print("Raja: 'Kita akan menjalin negosiasi damai untuk menyelamatkan rakyat'")
        kingdom.diplomasi += 30
        kingdom.sumber_daya += 200
        kingdom.moral -= 10
        kingdom.pertahanan -= 10
        print(f"→ Diplomasi meningkat! {kingdom.diplomasi}%")
        print(f"→ Sumber daya bertambah. Total: {kingdom.sumber_daya}")
        return "diplomatis"
    
    else:
        print("\n✅ Anda memilih jalur STRATEGIS!")
        print("Raja: 'Kita harus cerdas dalam menghadapi tantangan ini'")
        kingdom.pertahanan += 15
        kingdom.sumber_daya -= 100
        kingdom.moral += 5
        return "strategis"

def scene_2_ancaman(kingdom, jalur):
    """Scene kedua: Ancaman dari musuh"""
    print("\n\n🏯 SCENE 2: BERITA DARI PERBATASAN")
    print("-"*50)
    time.sleep(1)
    
    print("\n📢 Seorang kurir datang dengan tergopoh-gopoh...")
    print("Kurir: 'Yang Mulia! Pasukan Diponegoro sudah bergerak!')")
    print("       'Mereka akan tiba di pinggiran kerajaan dalam 3 hari!'\n")
    
    tampilkan_stats(kingdom)
    
    if jalur == "agresif":
        print("Jenderal Sentot: 'Dengan pasukan kita yang kuat, kita bisa menyerang lebih dulu!'")
    elif jalur == "diplomatis":
        print("Menteri Negara: 'Kita bisa mengirim utusan untuk berbicara langsung!'")
    else:
        print("Penasihat Strategis: 'Data intelijen kami siap untuk analisis!'")
    
    print("\n🎯 PILIHAN ANDA:\n")
    print("1️⃣  LAKUKAN SERANGAN PREEMPTIF")
    print("   (Cepat, tapi berisiko tinggi)")
    print("\n2️⃣  PERKUAT PERTAHANAN, TUNGGU MUSUH")
    print("   (Aman, tapi moral rakyat menurun)")
    print("\n3️⃣  KIRIM DELEGASI NEGOSIASI")
    print("   (Bisa menghindari perang, tapi rata musuh tidak percaya)\n")
    
    pilihan = input("Pilih (1/2/3): ").strip()
    hasil_pertempuran = None
    
    if pilihan == "1":
        print("\n⚔️  Anda memilih SERANGAN PREEMPTIF!")
        print("Raja: 'Bergerak maju! Jangan beri mereka kesempatan!'")
        kingdom.pasukan -= random.randint(500, 1500)
        kingdom.sumber_daya -= 400
        hasil_pertempuran = random.choice(["kemenangan", "stalemate"])
        
        if hasil_pertempuran == "kemenangan":
            print("\n🎉 HASIL: KEMENANGAN!")
            print("Pasukan Diponegoro mundur! Anda telah mengalahkan serangan pertama!")
            kingdom.moral += 25
            kingdom.pertahanan += 15
            print(f"→ Moral rakyat meningkat: {kingdom.moral}%")
        else:
            print("\n⚔️  HASIL: PERTEMPURAN SENGIT!")
            print("Kedua belah pihak menderita kerugian. Pertarungan berakhir dengan imbang.")
            kingdom.moral += 10
            print(f"→ Pasukan berkurang: {kingdom.pasukan}")
    
    elif pilihan == "2":
        print("\n🏯 Anda memilih PERKUAT PERTAHANAN!")
        print("Raja: 'Bangun benteng pertahanan! Setiap posisi harus terjaga!'")
        kingdom.pertahanan += 30
        kingdom.sumber_daya -= 200
        kingdom.moral -= 5
        print(f"→ Pertahanan meningkat drastis: {kingdom.pertahanan}%")
        hasil_pertempuran = "perang_panjang"
    
    else:
        print("\n🤝 Anda memilih DELEGASI NEGOSIASI!")
        print("Raja: 'Utusan kami akan berbicara dengan pemimpin mereka'")
        kingdom.diplomasi += 15
        hasil_pertempuran = "negosiasi"
    
    return hasil_pertempuran

def scene_3_akhir_perang(kingdom, hasil):
    """Scene terakhir: Penyelesaian cerita"""
    print("\n\n🏯 SCENE 3: PENENTU NASIB KERAJAAN")
    print("-"*50)
    
    tampilkan_stats(kingdom)
    
    if hasil == "kemenangan":
        print("📜 ENDING: KEMENANGAN SPEKTAKULER!")
        print("-"*50)
        print("Dengan kemenangan Anda, Kerajaan Yogyakarta kembali berdiri dengan kokoh.")
        print("Rakyat menyebut Anda sebagai 'Sultan Pemenang Perang'.")
        print(f"\nDalam catatan sejarah, {kingdom.nama_raja} dikenang sebagai pemimpin berani")
        print(f"yang berhasil mempertahankan kerajaan di masa-masa kritis.")
        print(f"\nKerajaan berkembang dengan pasukan {kingdom.pasukan} prajurit loyal")
        print(f"dan moral rakyat mencapai {kingdom.moral}%!")
        return "GOOD ENDING - KEMENANGAN 🎉"
    
    elif hasil == "stalemate":
        print("📜 ENDING: GENCATAN SENJATA")
        print("-"*50)
        print("Perang berakhir dengan kedua belah pihak kelelahan.")
        print("Anda dan Diponegoro sepakat untuk gencatan senjata sementara.")
        print(f"\n{kingdom.nama_raja}, meskipun tidak menang total, Anda telah terbukti")
        print("sebagai pemimpin yang tangguh dan bijak dalam krisis.")
        print(f"Kerajaan tetap berdiri dengan {kingdom.pasukan} prajurit.")
        return "NEUTRAL ENDING - DAMAI SEJAHTERA ⚖️"
    
    elif hasil == "perang_panjang":
        print("📜 ENDING: PERTAHANAN BERTAHAN")
        print("-"*50)
        print("Meskipun pertarungan berlangsung lama, Anda berhasil mempertahankan ibukota!")
        print("Musuh terdesak dan akhirnya menarik pasukan mereka.")
        print(f"\n{kingdom.nama_raja} menjadi legenda sebagai 'Penjaga Keraton'.")
        print(f"Rakyat hidup dalam damai untuk sementara. Pertahanan: {kingdom.pertahanan}%")
        return "GOOD ENDING - BERTAHAN KOKOH 🏯"
    
    elif hasil == "negosiasi":
        print("📜 ENDING: PERDAMAIAN MELALUI DIALOG")
        print("-"*50)
        print("Diplomasi Anda berhasil!")
        print(f"Utusan berhasil mengajak Diponegoro untuk berunding perdamaian.")
        print(f"\n{kingdom.nama_raja} dikenal sebagai 'Sultan Bijak' yang menyelamatkan")
        print("ribuan nyawa dengan dialog, bukan perang.")
        print(f"\nKerajaan Yogyakarta memasuki era baru dengan stabilitas dan perdamaian.")
        print(f"Sumber daya: {kingdom.sumber_daya}, Diplomasi: {kingdom.diplomasi}%")
        return "BEST ENDING - PERDAMAIAN SEJATI ✨"

def game_utama():
    print("\n🎮 SELAMAT DATANG DI 'SULTAN YOGYAKARTA: PERANG PUSAKA' 🎮\n")
    time.sleep(1)
    
    nama = input("Siapa nama Anda, Yang Mulia (Sultan)? ").strip()
    if not nama:
        nama = "Pakunegara"
    
    # Buat objek kerajaan
    kingdom = KingdomStats(nama)
    
    # Jalankan cerita
    intro_cerita(kingdom)
    
    # Scene 1: Memilih strategi awal
    jalur = scene_1_rapat_dewan(kingdom)
    time.sleep(2)
    
    # Scene 2: Ancaman musuh
    hasil = scene_2_ancaman(kingdom, jalur)
    time.sleep(2)
    
    # Scene 3: Akhir cerita
    ending = scene_3_akhir_perang(kingdom, hasil)
    
    print("\n" + "="*50)
    print(ending)
    print("="*50)
    print("\n🎮 TERIMA KASIH TELAH BERMAIN! 🎮")
    print("Tekan Enter untuk keluar...")
    input()
    
if __name__ == "__main__":
    game_utama()