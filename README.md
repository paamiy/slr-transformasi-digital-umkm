# Transformasi Digital dan Penciptaan Nilai Bisnis pada UMKM: Data dan Skrip Tinjauan Bibliometrik dan Sistematis

Repositori ini berisi data dan skrip Python untuk artikel *Transformasi Digital dan Penciptaan Nilai Bisnis pada UMKM: Tinjauan Bibliometrik dan Sistematis 2022-2026*. Semua angka di artikel dapat dihasilkan ulang dari skrip di sini.

## Sumber data

- **Basis data:** [OpenAlex](https://openalex.org), data terbuka dengan lisensi CC0
- **Tanggal pengambilan:** 5 Desember 2026
- **Search string** (dicari di judul dan abstrak):

```
("digital transformation" OR digitalization OR digitalisation OR "IT business value" OR "business value of IT")
AND (SME OR SMEs OR MSME OR MSMEs OR "small and medium" OR "small business" OR "micro enterprise")
AND ("business value" OR "value creation" OR "IT value" OR "digital value" OR "firm performance"
     OR "business performance" OR "organizational performance" OR "digital capability" OR "dynamic capability")
```

- **Filter:** artikel dan review, bahasa Inggris

## Alur seleksi (PRISMA 2020)

| Tahap | Jumlah |
|---|---|
| Rekaman teridentifikasi | 3.650 |
| Setelah pembersihan (duplikat, abstrak kosong, sumber bajakan) | 3.536 |
| Jurnal CWTS Core | 964 |
| Korpus bibliometrik 2022-2026 | 874 |
| Artikel untuk sintesis mekanisme | 309 |

## Isi repositori

| Folder / file | Isi |
|---|---|
| `scripts/fetch.py` | Mengambil data dari API OpenAlex |
| `scripts/clean.py` | Rekonstruksi abstrak, deduplikasi, penyaringan CWTS Core |
| `scripts/biblio.py` | Statistik deskriptif, desain penelitian, lensa teori, mekanisme |
| `scripts/topics.py` | Topic modeling NMF (7 tema) |
| `scripts/refs.py` | Referensi paling dikutip dan sitasi model IT business value |
| `scripts/screen.py` | Penyaringan artikel untuk sintesis mekanisme |
| `scripts/count.py` | Uji perbandingan varian search string |
| `scripts/oa.py` | Fungsi bantu pemanggilan API |
| `data/korpus_2022_2026.csv` | 874 artikel korpus akhir, lengkap dengan abstrak dan referensi |
| `hasil/` | Keluaran analisis: statistik, tema, referensi teratas, korpus sintesis |

## Cara menjalankan ulang

Jalankan dari folder utama repositori:

```
pip install -r requirements.txt
python scripts/fetch.py      # mengambil data mentah (sekitar 3.650 rekaman)
python scripts/clean.py      # membuat data/korpus_utama_core.csv
python scripts/biblio.py     # membuat data/korpus_2022_2026.csv dan hasil/stats.json
python scripts/topics.py
python scripts/refs.py
python scripts/screen.py
```

Catatan: OpenAlex terus diperbarui, sehingga pengambilan ulang di tanggal lain dapat menghasilkan jumlah yang sedikit berbeda. Untuk mereplikasi angka artikel secara persis, gunakan `data/korpus_2022_2026.csv` dan mulai dari `biblio.py`.

## Keterbatasan

1. Desain penelitian, lensa teori, dan mekanisme diklasifikasikan dengan kamus kata kunci pada judul dan abstrak. Kamus lengkapnya ada di `scripts/biblio.py`.
2. OpenAlex tidak menyimpan abstrak dari sebagian penerbit, sehingga artikel lama bisa kurang terwakili.
