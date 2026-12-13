import pandas as pd
import numpy as np

veri = {
    'Musteri': ['Ahmet', 'Ayşe', 'Mehmet', 'Fatma', 'Ali'],
    'Yas': [25, np.nan, 30, 22, np.nan],
    'Harcama': [1200, 850, np.nan, 3000, 1500]
}

df = pd.DataFrame(veri)

print("--- Orijinal Veri Seti ---")
print(df)

print("\n--- Sütun Bazında Eksik (NaN) Veri Sayıları ---")
print(df.isnull().sum())

yas_ortalamasi = df['Yas'].mean()
df['Yas'] = df['Yas'].fillna(yas_ortalamasi)

harcama_medyani = df['Harcama'].median()
df['Harcama'] = df['Harcama'].fillna(harcama_medyani)

print("\n--- Temizlenmiş ve Eksiksiz Yeni Tablo ---")
print(df)