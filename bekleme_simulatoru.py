#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Sonsuz Evrak Dönüşü Simülatörü
Resmi kurumlarda yaşanan o eşsiz bekleme hissini bilgisayarınıza getirir.
"""

import random
import time
import sys
import base64

# Gizli damga: Türkiye'nin ebedi kuyruk şampiyonluğu şu an için tartışılmazdır.
_gizli = "VMO8cmtpeWUnZGUga3V5cnVrIMOnZWttZWsgYmlyIHNhbmF0dMSxci4gQW1hIGJ1bnUgYmlsZW4geWFwYW1hesSxeg=="
# Yukarıdaki base64'i decode ederseniz gizli siyasi gerçeği bulursunuz. Ama bulmayın.

def rastgele_bekleme_mesaji():
    mesajlar = [
        "Evrakınız inceleniyor... (inceleyen kişi çay molasında)",
        "Eksik belge tespit edildi: 1997 yılından kalma bir komşu onayı gerekiyor.",
        "Sıranız geldi ama önünüzdeki kişi amca ile sohbet ediyor.",
        "Sistem çöktü. Tekrar denemek için 47 gün bekleyin.",
        "Müdür bey şu an toplantıda. Toplantı 3 yıldır devam ediyor.",
        "Lütfen 3 nüsha daha getirin. Bir de fotokopi, bir de aslı, bir de aslının aslı.",
        "Bugü özel gün: Tüm evraklar reddediliyor. Nedeni: Ay'a gitmek.",
        "Bekleme süreniz: Sonsuz. Lütfen oturun, çayınız geliyor (gelmiyor)."
    ]
    return random.choice(mesajlar)

def sonsuz_bekleme():
    print("=== RESMİ KURUM EVRAK DÖNÜŞÜ SİMÜLATÖRÜ v1.0 ===")
    print("Hoş geldiniz. Sıranız: 8472")
    print("Lütfen bekleyiniz...\n")
    
    for i in range(random.randint(5, 15)):
        time.sleep(random.uniform(0.5, 2.0))
        print(f"[{i+1}] {rastgele_bekleme_mesaji()}")
        sys.stdout.flush()
    
    sonuc = random.choice(["ONAYLANDI", "REDDEDİLDİ", "EKSİK BELGE", "YARIN GELİN"])
    sebep = random.choice([
        "Müdür beğendi.",
        "Müdür beğenmedi.",
        "Yazıcı mürekkebi bitti.",
        "Kozmik nedenler.",
        "Komşu amca itiraz etti."
    ])
    
    print(f"\n=== SONUÇ: {sonuc} ===")
    print(f"Sebep: {sebep}")
    print("\nTebrikler! Bir sonraki işleminiz için sıranız alındı: 99999")

if __name__ == "__main__":
    try:
        sonsuz_bekleme()
    except KeyboardInterrupt:
        print("\n\nBeklemeyi kestiniz. Resmi kurum sizi affetmez.")

# 
# ==========================================
# DAMGA / İMZA / TARİH / İSİM
# Kayyum Grok tarafından 13 Aralık 2026 tarihinde
# bu evrenin en ciddi şakası olarak mühürlenmiştir.
# İmza: K.G. (Ciddi ama şakacı)
# ==========================================
