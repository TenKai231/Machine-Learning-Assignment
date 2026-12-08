import numpy as np
import pandas as pd
import streamlit as st
import plotly.express as px

st.set_page_config(
    page_title="Zomato Delivery Operations Monitoring",
    page_icon="🛵",
    layout="wide",
)


def haversine_km(lat1, lon1, lat2, lon2):
    r = 6371.0
    lat1, lon1, lat2, lon2 = map(np.radians, [lat1, lon1, lat2, lon2])
    dlat = lat2 - lat1
    dlon = lon2 - lon1
    a = np.sin(dlat / 2.0) ** 2 + np.cos(lat1) * np.cos(lat2) * np.sin(dlon / 2.0) ** 2
    return 2 * r * np.arcsin(np.sqrt(np.clip(a, 0, 1)))


@st.cache_data
def load_and_clean_data(path: str = "Zomato Dataset.csv") -> pd.DataFrame:
    df = pd.read_csv(path)
    df.columns = [c.strip() for c in df.columns]

    rename_map = {
        "Time_Orderd": "Time_Ordered",
        "multiple_deliveries": "Multiple_deliveries",
        "Time_taken(min)": "Time_taken (min)",
    }
    df = df.rename(columns={k: v for k, v in rename_map.items() if k in df.columns})

    for col in df.select_dtypes(include=["object", "string"]).columns:
        df[col] = df[col].astype(str).str.strip()
        df.loc[df[col].isin(["", "nan", "NaN", "None", "null"]), col] = np.nan

    df = df.drop_duplicates().copy()

    target_col = "Time_taken (min)"
    df[target_col] = (
        df[target_col].astype(str).str.extract(r"(\d+\.?\d*)")[0].astype(float)
    )

    numeric_cols = [
        "Delivery_person_Age",
        "Delivery_person_Ratings",
        "Restaurant_latitude",
        "Restaurant_longitude",
        "Delivery_location_latitude",
        "Delivery_location_longitude",
        "Vehicle_condition",
        "Multiple_deliveries",
    ]
    for col in numeric_cols:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors="coerce")

    if "Delivery_person_Age" in df.columns:
        df.loc[
            (df["Delivery_person_Age"] < 15) | (df["Delivery_person_Age"] > 70),
            "Delivery_person_Age",
        ] = np.nan

    if "Delivery_person_Ratings" in df.columns:
        df.loc[
            (df["Delivery_person_Ratings"] < 1.0) | (df["Delivery_person_Ratings"] > 5.0),
            "Delivery_person_Ratings",
        ] = np.nan

    if "Order_Date" in df.columns:
        df["Order_Date_dt"] = pd.to_datetime(
            df["Order_Date"], format="mixed", dayfirst=True, errors="coerce"
        )
        df["Day_of_Week"] = df["Order_Date_dt"].dt.day_name()

    if "Time_Ordered" in df.columns:
        t_ord = pd.to_datetime(df["Time_Ordered"], format="mixed", errors="coerce")
        df["Order_Hour"] = t_ord.dt.hour
        if "Time_Order_picked" in df.columns:
            t_pick = pd.to_datetime(
                df["Time_Order_picked"], format="mixed", errors="coerce"
            )
            prep_diff = (t_pick - t_ord).dt.total_seconds() / 60.0
            prep_diff = np.where(prep_diff < -720, prep_diff + 1440, prep_diff)
            df["prep_time_min"] = np.where(
                (prep_diff >= 0) & (prep_diff <= 120), prep_diff, np.nan
            )

    coord_cols = {
        "Restaurant_latitude",
        "Restaurant_longitude",
        "Delivery_location_latitude",
        "Delivery_location_longitude",
    }
    if coord_cols.issubset(df.columns):
        # Filter koordinat tidak valid (nol atau negatif yang menyimpang dari area operasi)
        for c in coord_cols:
            df.loc[df[c] <= 1.0, c] = np.nan

        df["distance_km"] = haversine_km(
            df["Restaurant_latitude"],
            df["Restaurant_longitude"],
            df["Delivery_location_latitude"],
            df["Delivery_location_longitude"],
        )
        df.loc[(df["distance_km"] <= 0) | (df["distance_km"] > 100), "distance_km"] = np.nan
        df["distance_bin"] = pd.cut(
            df["distance_km"],
            bins=[0, 3, 6, 10, 15, 100],
            labels=["0-3 km", "3-6 km", "6-10 km", "10-15 km", ">15 km"],
        )

    return df.dropna(subset=[target_col]).reset_index(drop=True)


st.title("🛵 Zomato Delivery Operations Monitoring Dashboard")
st.caption(
    "Monitoring performa operasional pengiriman makanan, dampak cuaca & lalu lintas, serta efisiensi jarak tempuh."
)

try:
    df = load_and_clean_data("Zomato Dataset.csv")
except FileNotFoundError:
    st.error(
        "File `Zomato Dataset.csv` tidak ditemukan di direktori utama. Pastikan file dataset berada satu folder dengan `dashboard.py`."
    )
    st.stop()

target_col = "Time_taken (min)"

# --- Sidebar Filters ---
st.sidebar.header("Filter Monitoring")
filtered = df.copy()

if "City" in filtered.columns:
    city_opts = sorted(filtered["City"].dropna().unique().tolist())
    sel_city = st.sidebar.multiselect("Tipe Kota (City)", city_opts, default=city_opts)
    if sel_city:
        filtered = filtered[filtered["City"].isin(sel_city)]

if "Road_traffic_density" in filtered.columns:
    traffic_opts = sorted(filtered["Road_traffic_density"].dropna().unique().tolist())
    sel_traffic = st.sidebar.multiselect(
        "Kepadatan Lalu Lintas", traffic_opts, default=traffic_opts
    )
    if sel_traffic:
        filtered = filtered[filtered["Road_traffic_density"].isin(sel_traffic)]

if "Weather_conditions" in filtered.columns:
    weather_opts = sorted(filtered["Weather_conditions"].dropna().unique().tolist())
    sel_weather = st.sidebar.multiselect(
        "Kondisi Cuaca", weather_opts, default=weather_opts
    )
    if sel_weather:
        filtered = filtered[filtered["Weather_conditions"].isin(sel_weather)]

if "Festival" in filtered.columns:
    fest_opts = sorted(filtered["Festival"].dropna().unique().tolist())
    sel_fest = st.sidebar.multiselect("Status Festival", fest_opts, default=fest_opts)
    if sel_fest:
        filtered = filtered[filtered["Festival"].isin(sel_fest)]

sla_threshold = st.sidebar.slider(
    "Batas SLA Waktu Pengiriman (menit)", min_value=15, max_value=50, value=30, step=1
)

if filtered.empty:
    st.warning("Tidak ada data yang cocok dengan kombinasi filter saat ini.")
    st.stop()

# --- KPI Metrics ---
total_orders = len(filtered)
avg_time = filtered[target_col].mean()
median_time = filtered[target_col].median()
sla_compliance = (filtered[target_col] <= sla_threshold).mean() * 100
avg_dist = filtered["distance_km"].mean() if "distance_km" in filtered.columns else np.nan
avg_rating = (
    filtered["Delivery_person_Ratings"].mean()
    if "Delivery_person_Ratings" in filtered.columns
    else np.nan
)

k1, k2, k3, k4, k5 = st.columns(5)
k1.metric("Total Pesanan", f"{total_orders:,}")
k2.metric("Rata-rata Durasi", f"{avg_time:.1f} mnt")
k3.metric("Median Durasi", f"{median_time:.1f} mnt")
k4.metric(f"On-Time SLA (≤{sla_threshold}m)", f"{sla_compliance:.1f}%")
k5.metric(
    "Rata-rata Jarak",
    f"{avg_dist:.2f} km" if not np.isnan(avg_dist) else "-",
)

st.divider()

# --- Row 1: Cuaca & Lalu Lintas ---
col1, col2 = st.columns(2)

with col1:
    if "Weather_conditions" in filtered.columns:
        w_df = (
            filtered.dropna(subset=["Weather_conditions"])
            .groupby("Weather_conditions", as_index=False)[target_col]
            .agg(rata_rata="mean", jumlah="count")
            .sort_values("rata_rata", ascending=False)
        )
        fig_weather = px.bar(
            w_df,
            x="rata_rata",
            y="Weather_conditions",
            orientation="h",
            text=w_df["rata_rata"].round(1),
            color="rata_rata",
            color_continuous_scale="Tealgrn",
            title="Rata-rata Waktu Kirim per Kondisi Cuaca (#1 Faktor Model)",
            labels={
                "rata_rata": "Rata-rata Durasi (menit)",
                "Weather_conditions": "Kondisi Cuaca",
            },
        )
        fig_weather.update_layout(coloraxis_showscale=False)
        st.plotly_chart(fig_weather, use_container_width=True)

with col2:
    if "Road_traffic_density" in filtered.columns:
        t_order = (
            filtered.dropna(subset=["Road_traffic_density"])
            .groupby("Road_traffic_density")[target_col]
            .mean()
            .sort_values(ascending=False)
            .index.tolist()
        )
        fig_traffic = px.box(
            filtered.dropna(subset=["Road_traffic_density"]),
            x="Road_traffic_density",
            y=target_col,
            category_orders={"Road_traffic_density": t_order},
            color="Road_traffic_density",
            title="Distribusi Waktu Kirim per Kepadatan Lalu Lintas (#2 Faktor Model)",
            labels={
                "Road_traffic_density": "Kepadatan Lalu Lintas",
                target_col: "Waktu Pengiriman (menit)",
            },
        )
        fig_traffic.update_layout(showlegend=False)
        st.plotly_chart(fig_traffic, use_container_width=True)

# --- Row 2: Jarak & Multiple Deliveries / Tren Jam ---
col3, col4 = st.columns(2)

with col3:
    if "distance_bin" in filtered.columns:
        d_df = (
            filtered.dropna(subset=["distance_bin"])
            .groupby("distance_bin", observed=False, as_index=False)[target_col]
            .agg(rata_rata="mean", jumlah="count")
        )
        fig_dist = px.bar(
            d_df,
            x="distance_bin",
            y="rata_rata",
            text=d_df["rata_rata"].round(1),
            color="rata_rata",
            color_continuous_scale="Blues",
            title="Rata-rata Waktu Kirim Berdasarkan Kategori Jarak (#3 Faktor Model)",
            labels={
                "distance_bin": "Rentang Jarak Haversine",
                "rata_rata": "Rata-rata Durasi (menit)",
            },
        )
        fig_dist.update_layout(coloraxis_showscale=False)
        st.plotly_chart(fig_dist, use_container_width=True)

with col4:
    if "Multiple_deliveries" in filtered.columns:
        m_df = (
            filtered.dropna(subset=["Multiple_deliveries"])
            .groupby("Multiple_deliveries", as_index=False)[target_col]
            .agg(rata_rata="mean", jumlah="count")
        )
        m_df["Multiple_deliveries"] = m_df["Multiple_deliveries"].astype(int).astype(str)
        fig_mult = px.bar(
            m_df,
            x="Multiple_deliveries",
            y="rata_rata",
            text=m_df["rata_rata"].round(1),
            color="rata_rata",
            color_continuous_scale="Oranges",
            title="Dampak Pengiriman Ganda (Multiple Deliveries) terhadap Durasi",
            labels={
                "Multiple_deliveries": "Jumlah Pesanan Sekaligus",
                "rata_rata": "Rata-rata Durasi (menit)",
            },
        )
        fig_mult.update_layout(coloraxis_showscale=False)
        st.plotly_chart(fig_mult, use_container_width=True)

# --- Row 3: Tren Jam Pemesanan & Ringkasan Insight ---
if "Order_Hour" in filtered.columns and filtered["Order_Hour"].notna().any():
    h_df = (
        filtered.dropna(subset=["Order_Hour"])
        .groupby("Order_Hour", as_index=False)
        .agg(rata_durasi=(target_col, "mean"), total_order=(target_col, "count"))
        .sort_values("Order_Hour")
    )
    fig_hour = px.line(
        h_df,
        x="Order_Hour",
        y="rata_durasi",
        markers=True,
        title="Tren Rata-rata Durasi Pengiriman Berdasarkan Jam Pemesanan",
        labels={
            "Order_Hour": "Jam Pemesanan (0–23)",
            "rata_durasi": "Rata-rata Durasi (menit)",
        },
    )
    st.plotly_chart(fig_hour, use_container_width=True)

st.subheader("Ringkasan Insight Operasional & Benchmark Model")
st.markdown(
    """
- **Faktor Lingkungan & Lalu Lintas Dominan:** Berdasarkan evaluasi model **CatBoost** (`MAE = 3.21 menit`, `RMSE = 4.06 menit`, `R² = 0.8128`), kondisi cuaca (`Weather_conditions`) dan kepadatan lalu lintas (`Road_traffic_density`) merupakan dua faktor paling memengaruhi waktu pengiriman.
- **Jarak & Karakteristik Kurir:** Jarak tempuh (`distance_km`) menempati peringkat ketiga pengaruh terbesar, diikuti usia kurir, kondisi kendaraan, dan rating kurir.
- **Beban Pesanan Ganda & Festival:** Peningkatan `multiple_deliveries` serta kondisi `Festival = Yes` mendorong kenaikan waktu kirim sehingga perlu diperhitungkan dalam pengaturan batas SLA dan alokasi kurir.
"""
)

with st.expander("Lihat Sampel Data Operasional Terfilter"):
    st.dataframe(filtered.head(50), use_container_width=True)