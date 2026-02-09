# 🎮 SULTAN YOGYAKARTA: PERANG PUSAKA

Game petualangan interaktif berbasis teks yang ditetapkan di Keraton Yogyakarta abad ke-19!

## 📖 Cerita

Anda dinobatkan sebagai Sultan Yogyakarta yang baru. Kerajaan menghadapi krisis besar:
- **Kompeni Belanda** mulai memperkuat posisi
- **Pemimpin pemberontak Diponegoro** mengobarkan perlawanan dari timur
- **Rakyat** mendesak Anda untuk mengambil tindakan tegas
- **Persediaan** mulai menipis

Sebagai seorang pemimpin, Anda harus membuat keputusan strategis untuk mempertahankan kerajaan!

## 🎮 Cara Bermain

1. Jalankan game dengan:
   ```bash
   python main.py
   ```

2. Masukkan nama Sultan Anda

3. Buat keputusan strategis di tiga scene besar:
   - **Scene 1**: Memilih strategi pertahanan (Agresif, Diplomatis, atau Strategis)
   - **Scene 2**: Merespons ancaman musuh (Serangan, Pertahanan, atau Negosiasi)
   - **Scene 3**: Melihat hasil akhir dari pilihan Anda

## 📊 Statistik Kerajaan

Setiap keputusan mempengaruhi 6 statistik penting:

- **⚔️ Pasukan**: Jumlah prajurit yang siap bertarung
- **💰 Sumber Daya**: Bahan baku untuk keberlanjutan kerajaan
- **😊 Moral Kerajaan**: Semangat rakyat dan tentara
- **🏯 Pertahanan**: Kekuatan pertahanan fisik kerajaan
- **🤝 Diplomasi**: Kemampuan bernegosiasi dan membuat perdamaian
- **📅 Tahun**: Tahun dalam cerita (dimulai 1850)

## 🎯 Strategi Pertama (Scene 1)

### 1️⃣ AGRESIF
- ✅ Pasukan +2000
- ❌ Sumber Daya -300
- ✅ Moral +15, Pertahanan +20

### 2️⃣ DIPLOMATIS
- ✅ Diplomasi +30
- ✅ Sumber Daya +200
- ❌ Moral -10, Pertahanan -10

### 3️⃣ STRATEGIS
- ✅ Pertahanan +15
- ❌ Sumber Daya -100
- ✅ Moral +5

## ⚔️ Respons Musuh (Scene 2)

### 1️⃣ SERANGAN PREEMPTIF
Menyerang lebih dulu sebelum musuh siap
- Hasil: Kemenangan atau Pertempuran Sengit (random)
- Risiko: Pasukan mundur 500-1500

### 2️⃣ PERKUAT PERTAHANAN
Membangun sistem pertahanan berlapis
- Hasil: Perang Panjang (pertahanan bertahan)
- Kepastian: Moral rakyat menurun sedikit

### 3️⃣ DELEGASI NEGOSIASI
Mengirim utusan untuk berbicara dengan musuh
- Hasil: Negosiasi perdamaian
- Tujuan: Menghindari pertempuran besar

## 🏆 Ending Games

Terdapat 4 kemungkinan ending berdasarkan keputusan Anda:

### 🎉 GOOD ENDING - KEMENANGAN
- Tercapai melalui serangan preemptif yang berhasil
- Sultan dikenang sebagai "Sultan Pemenang Perang"
- Kerajaan berkembang dengan pasukan loyal

### ⚖️ NEUTRAL ENDING - DAMAI SEJAHTERA
- Hasil dari pertempuran sengit (stalemate)
- Kedua belah pihak sepakat gencatan senjata
- Sultan bijak dalam krisis

### 🏯 GOOD ENDING - BERTAHAN KOKOH
- Hasil dari pertahanan berlapis yang kuat
- Musuh terdesak dan mundur
- Sultan dikenal sebagai "Penjaga Keraton"

### ✨ BEST ENDING - PERDAMAIAN SEJATI
- Hasil dari negosiasi diplomatis yang sukses
- Ribuan nyawa terselamatkan tanpa perang
- Sultan dikenal sebagai "Sultan Bijak"

## 🛠️ Teknologi

- **Bahasa**: Python 3
- **Fitur**: 
  - Sistem statistik dinamis
  - Cerita branching dengan multiple endings
  - Randomized battle outcomes
  - Rich text formatting dengan emoji

## 📝 Struktur Kode

```python
main.py
├── KingdomStats (class)
├── tampilkan_stats() - menampilkan statistik kerajaan
├── intro_cerita() - pengenalan cerita
├── scene_1_rapat_dewan() - pilihan strategi pertama
├── scene_2_ancaman() - respons terhadap ancaman musuh
├── scene_3_akhir_perang() - penyelesaian dan ending
└── game_utama() - fungsi utama game
```

## 🎓 Pembelajaran Historis

Game ini terinspirasi dari periode historis nyata:
- **Keraton Yogyakarta** sebagai setting utama
- **Abad ke-19** saat kolonialisme intensif
- **Perang Diponegoro** sebagai konteks sejarah
- Keputusan strategis raja saat menghadapi tantangan eksternal

## 🚀 Cara Menjalankan

```bash
# Clone repository atau navigate ke folder
cd /workspaces/adventure_bot

# Jalankan game
python main.py
```

Nikmati petualangan Anda sebagai Sultan Yogyakarta! 👑

---

**Dibuat dengan ❤️ untuk pencinta sejarah dan game interaktif**