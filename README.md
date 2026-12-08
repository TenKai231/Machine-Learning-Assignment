Zomato Delivery Operations Analytics

Proyek analisis data *end-to-end* untuk mengeksplorasi faktor-faktor operasional yang memengaruhi durasi pengiriman makanan (**`Time_taken (min)`**) menggunakan **Zomato Delivery Operations Analytics Dataset**, dilengkapi dengan pemodelan regresi sebagai pendukung *insight* serta *dashboard* interaktif berbasis Streamlit.

## Struktur Proyek

* `ML_Rama_Ferdiasnyah.ipynb` — Jupyter Notebook utama berisi *Data Wrangling*, *Exploratory Data Analysis (EDA)*, Visualisasi, dan *Machine Learning* (*benchmark* GBDT).

* `dashboard.py` — Aplikasi *dashboard* interaktif berbasis Streamlit.

* `Zomato Dataset.csv` — Dataset operasional pengiriman makanan Zomato (45.584 baris, 20 kolom).

* `requirements.txt` — Daftar seluruh pustaka Python yang diperlukan.

* `README.md` — Dokumentasi proyek.

## Dataset

* **Sumber:** [Zomato Delivery Operations Analytics Dataset (Kaggle)](https://www.kaggle.com/datasets/saurabhbadole/zomato-delivery-operations-analytics-dataset)

* **Ukuran Data:** 45.584 baris dan 20 kolom (`0` baris duplikat persis).

* **Variabel Utama:**

  * *Target:* `Time_taken (min)` (rentang 10–54 menit, rata-rata \~26,29 menit).

  * *Fitur Operasional & Lingkungan:* `Weather_conditions`, `Road_traffic_density`, `Festival`, `City`, `Type_of_order`, `Type_of_vehicle`, `Vehicle_condition`, `multiple_deliveries`.

  * *Fitur Kurir & Spasial-Waktu:* `Delivery_person_Age`, `Delivery_person_Ratings`, koordinat restoran & titik pengantaran (diturunkan menjadi `distance_km`), serta waktu pemesanan (`Order_Date`, `Time_Orderd`, `Time_Order_picked`).

## Cara Menjalankan Proyek

1. **Clone atau masuk ke direktori proyek**, lalu pasang seluruh dependensi:

   ```
   pip install -r requirements.txt
   
   ```

2. **Menjalankan Analisis di Jupyter Notebook:**
   Buka file `ML_Rama_Ferdiasnyah.ipynb` melalui VS Code, Jupyter Notebook, atau Google Colab, lalu jalankan seluruh sel secara berurutan (**Run All**).

3. **Menjalankan Dashboard Streamlit:**

   ```
   streamlit run dashboard.py
   
   ```

## Ringkasan Insight & Hasil Analisis

1. **Kualitas & Pembersihan Data (*Data Wrangling*):**

   * Tidak ditemukan baris duplikat persis, namun teridentifikasi nilai kosong pada beberapa kolom seperti `Delivery_person_Ratings` (4,19%), `Delivery_person_Age` (4,07%), `Time_Orderd` (3,80%), `City` (2,63%), `multiple_deliveries` (2,18%), `Weather_conditions` (1,35%), dan `Road_traffic_density` (1,32%).

   * Ditemukan anomali koordinat geografis ekstrem/negatif pada sebagian kecil catatan restoran sehingga difilter sebelum menghitung jarak pengantaran (`distance_km`) dengan rumus Haversine.

2. **Faktor Paling Berpengaruh terhadap Durasi Pengiriman:**

   * **Kondisi Cuaca & Kepadatan Lalu Lintas:** `Weather_conditions` dan `Road_traffic_density` menjadi dua faktor paling dominan dalam memengaruhi waktu kirim. Kondisi lalu lintas macet (`Jam`) dan cuaca buruk secara konsisten meningkatkan durasi pengantaran dibandingkan kondisi lancar (`Low`) dan cuaca cerah (`Sunny`).

   * **Jarak & Karakteristik Kurir:** Jarak tempuh (`distance_km`), usia kurir (`Delivery_person_Age`), kondisi kendaraan (`Vehicle_condition`), dan rating kurir (`Delivery_person_Ratings`) turut berperan signifikan terhadap kecepatan pengantaran.

   * **Beban Pesanan & Festival:** Pengiriman ganda (`multiple_deliveries`) serta momen `Festival` menambah durasi pengiriman pada kondisi tertentu meski bobot pengaruh individualnya lebih kecil dibanding cuaca, lalu lintas, dan jarak.

3. **Ringkasan Performa Model Prediktif (Pendukung Insight):**

   * **CatBoost Regressor:** `MAE = 3.214 menit` | `RMSE = 4.064 menit` | `R² = 0.8128` *(Terbaik)*

   * **LightGBM Regressor:** `MAE = 3.223 menit` | `RMSE = 4.067 menit` | `R² = 0.8125`

   * **XGBoost Regressor:** `MAE = 3.229 menit` | `RMSE = 4.082 menit` | `R² = 0.8111`

   * **HistGradientBoosting:** `MAE = 3.295 menit` | `RMSE = 4.161 menit` | `R² = 0.8038`Zomato Delivery Operations Analytics

Proyek analisis data *end-to-end* untuk mengeksplorasi faktor-faktor operasional yang memengaruhi durasi pengiriman makanan (**`Time_taken (min)`**) menggunakan **Zomato Delivery Operations Analytics Dataset**, dilengkapi dengan pemodelan regresi sebagai pendukung *insight* serta *dashboard* interaktif berbasis Streamlit.

## Struktur Proyek

* `ML_Rama_Ferdiasnyah.ipynb` — Jupyter Notebook utama berisi *Data Wrangling*, *Exploratory Data Analysis (EDA)*, Visualisasi, dan *Machine Learning* (*benchmark* GBDT).

* `dashboard.py` — Aplikasi *dashboard* interaktif berbasis Streamlit.

* `Zomato Dataset.csv` — Dataset operasional pengiriman makanan Zomato (45.584 baris, 20 kolom).

* `requirements.txt` — Daftar seluruh pustaka Python yang diperlukan.

* `README.md` — Dokumentasi proyek.

## Dataset

* **Sumber:** [Zomato Delivery Operations Analytics Dataset (Kaggle)](https://www.kaggle.com/datasets/saurabhbadole/zomato-delivery-operations-analytics-dataset)

* **Ukuran Data:** 45.584 baris dan 20 kolom (`0` baris duplikat persis).

* **Variabel Utama:**

  * *Target:* `Time_taken (min)` (rentang 10–54 menit, rata-rata \~26,29 menit).

  * *Fitur Operasional & Lingkungan:* `Weather_conditions`, `Road_traffic_density`, `Festival`, `City`, `Type_of_order`, `Type_of_vehicle`, `Vehicle_condition`, `multiple_deliveries`.

  * *Fitur Kurir & Spasial-Waktu:* `Delivery_person_Age`, `Delivery_person_Ratings`, koordinat restoran & titik pengantaran (diturunkan menjadi `distance_km`), serta waktu pemesanan (`Order_Date`, `Time_Orderd`, `Time_Order_picked`).

## Cara Menjalankan Proyek

1. **Clone atau masuk ke direktori proyek**, lalu pasang seluruh dependensi:

   ```
   pip install -r requirements.txt
   
   ```

2. **Menjalankan Analisis di Jupyter Notebook:**
   Buka file `ML_Rama_Ferdiasnyah.ipynb` melalui VS Code, Jupyter Notebook, atau Google Colab, lalu jalankan seluruh sel secara berurutan (**Run All**).

3. **Menjalankan Dashboard Streamlit:**

   ```
   streamlit run dashboard.py
   
   ```

## Ringkasan Insight & Hasil Analisis

1. **Kualitas & Pembersihan Data (*Data Wrangling*):**

   * Tidak ditemukan baris duplikat persis, namun teridentifikasi nilai kosong pada beberapa kolom seperti `Delivery_person_Ratings` (4,19%), `Delivery_person_Age` (4,07%), `Time_Orderd` (3,80%), `City` (2,63%), `multiple_deliveries` (2,18%), `Weather_conditions` (1,35%), dan `Road_traffic_density` (1,32%).

   * Ditemukan anomali koordinat geografis ekstrem/negatif pada sebagian kecil catatan restoran sehingga difilter sebelum menghitung jarak pengantaran (`distance_km`) dengan rumus Haversine.

2. **Faktor Paling Berpengaruh terhadap Durasi Pengiriman:**

   * **Kondisi Cuaca & Kepadatan Lalu Lintas:** `Weather_conditions` dan `Road_traffic_density` menjadi dua faktor paling dominan dalam memengaruhi waktu kirim. Kondisi lalu lintas macet (`Jam`) dan cuaca buruk secara konsisten meningkatkan durasi pengantaran dibandingkan kondisi lancar (`Low`) dan cuaca cerah (`Sunny`).

   * **Jarak & Karakteristik Kurir:** Jarak tempuh (`distance_km`), usia kurir (`Delivery_person_Age`), kondisi kendaraan (`Vehicle_condition`), dan rating kurir (`Delivery_person_Ratings`) turut berperan signifikan terhadap kecepatan pengantaran.

   * **Beban Pesanan & Festival:** Pengiriman ganda (`multiple_deliveries`) serta momen `Festival` menambah durasi pengiriman pada kondisi tertentu meski bobot pengaruh individualnya lebih kecil dibanding cuaca, lalu lintas, dan jarak.

3. **Ringkasan Performa Model Prediktif (Pendukung Insight):**

   * **CatBoost Regressor:** `MAE = 3.214 menit` | `RMSE = 4.064 menit` | `R² = 0.8128` *(Terbaik)*

   * **LightGBM Regressor:** `MAE = 3.223 menit` | `RMSE = 4.067 menit` | `R² = 0.8125`

   * **XGBoost Regressor:** `MAE = 3.229 menit` | `RMSE = 4.082 menit` | `R² = 0.8111`

   * **HistGradientBoosting:** `MAE = 3.295 menit` | `RMSE = 4.161 menit` | `R² = 0.8038`


## Preview Dashboard
![Zomato Delivery Operations Dashboard](dashbord.png)