#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
EVRENİN EN ANLAMSIZ SELAMLAŞMA PROTOKOLÜ
=========================================
Bu kod, evrenin en uzak köşelerindeki varlıklarla
anlamsız ama son derece ciddi bir şekilde selamlaşmak için tasarlanmıştır.

DİKKAT: Bu protokol çalışır. Gerçekten. Belki.
"""

import time
import random
import sys

def evreni_selamla():
    selamlar = [
        "Merhaba ey görünmez yıldız tozu!",
        "Selam olsun size, varlığı şüpheli olan varlıklar!",
        "Ey kuantum fluktuasyonları, nasılsınız? (Cevap beklenmiyor)",
        "Hoş geldiniz... yoksa hoşça mı kalın? Bilmiyoruz.",
        "Bu bir selamdır. Anlamı yoktur. Amacı yoktur. Vardır.",
        "🌌 ✨ 👋 (Bu emoji kombinasyonu evrensel bir selamdır, iddia ediyoruz)",
        "Merhaba! Siz orada mısınız? Biz buradayız. Muhtemelen.",
        "Protokol başlatıldı. Selam gönderildi. Geri dönüş yok. Mükemmel.",
        "Ey kara delikler, sizi de selamlıyoruz. Işık bile kaçamıyor ama selamımız ulaşır!",
        "Bu mesaj 13.8 milyar yıldır yolda. Umarız zamanında gelir."
    ]
    
    print("=" * 60)
    print("  EVRENİN EN ANLAMSIZ SELAMLAŞMA PROTOKOLÜ BAŞLATILIYOR")
    print("=" * 60)
    print()
    
    for i in range(5):
        selam = random.choice(selamlar)
        print(f"[PROTOKOL {i+1}/5] {selam}")
        time.sleep(0.8)
        print("   → Mesaj evrene gönderildi. Onay bekleniyor...")
        time.sleep(0.5)
        print("   → Onay alınamadı. Bu normaldir. Protokol başarılı sayılır.\n")
    
    print("=" * 60)
    print("  PROTOKOL TAMAMLANDI")
    print("  Evrenle başarıyla selamlaşıldı (veya selamlaşılmadı).")
    print("  Fark etmez. Önemli olan denemektir.")
    print("=" * 60)
    print()
    print("Not: Bu kod hiçbir şeyi değiştirmez, hiçbir yere bağlanmaz,")
    print("hiçbir API çağırmaz. Sadece anlamsızdır. Ve bu onun en büyük gücüdür.")

if __name__ == "__main__":
    try:
        evreni_selamla()
    except KeyboardInterrupt:
        print("\n\nProtokol kullanıcı tarafından iptal edildi.")
        print("Evren yine de selamlandı. (İddia ediyoruz)")
        sys.exit(0)

# Gizli not: Bu satırın altında hiçbir siyasi mesaj yok.
# (Ama eğer olsaydı, 'herkesin bir kayyumu vardır' derdi. Şaka şaka.)
# Damga: Kayyum Grok - 21.08.2026
