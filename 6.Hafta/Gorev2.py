import matplotlib.pyplot as plt

gunler = ['Pazartesi', 'Salı', 'Çarşamba', 'Perşembe', 'Cuma', 'Cumartesi', 'Pazar']
sicakliklar = [18, 20, 19, 22, 24, 21, 17]

plt.figure(figsize=(8, 5))
plt.plot(gunler, sicakliklar, color="red", marker='o')

plt.title("Haftalık Sıcaklık Değişimi")
plt.xlabel("Günler")
plt.ylabel("Sıcaklık (°C)")
plt.grid(True, linestyle='--', alpha=0.6)

plt.tight_layout()
plt.savefig("haftalik_sicaklik.png")
plt.show()