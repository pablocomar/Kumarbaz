import random


KARTLAR = [
    "2",
    "3",
    "4",
    "5",
    "6",
    "7",
    "8",
    "9",
    "10",
    "J",
    "Q",
    "K",
    "A",
]


def deste_olustur():
    deste = KARTLAR * 4
    random.shuffle(deste)
    return deste


def kart_degeri(el):
    toplam = 0
    as_sayisi = 0
    for kart in el:
        if kart in {"J", "Q", "K"}:
            toplam += 10
        elif kart == "A":
            as_sayisi += 1
            toplam += 11
        else:
            toplam += int(kart)

    while toplam > 21 and as_sayisi > 0:
        toplam -= 10
        as_sayisi -= 1

    return toplam


def kartlari_yaz(etiket, el, gizli=False):
    if gizli:
        print(f"{etiket}: [?, {el[1]}]")
    else:
        print(f"{etiket}: {el} (Toplam: {kart_degeri(el)})")


def oyun():
    print("Basit Blackjack Oyununa Hoş Geldin!\n")
    deste = deste_olustur()

    oyuncu = [deste.pop(), deste.pop()]
    dealer = [deste.pop(), deste.pop()]

    kartlari_yaz("Dealer", dealer, gizli=True)
    kartlari_yaz("Oyuncu", oyuncu)

    while True:
        if kart_degeri(oyuncu) > 21:
            print("Elin 21'i geçti. Kaybettin!")
            return

        secim = input("Kart çekilsin mi? (e/h): ").strip().lower()
        if secim == "e":
            oyuncu.append(deste.pop())
            kartlari_yaz("Oyuncu", oyuncu)
        elif secim == "h":
            break
        else:
            print("Lütfen 'e' ya da 'h' gir.")

    print("\nDealer açılıyor...")
    kartlari_yaz("Dealer", dealer)

    while kart_degeri(dealer) < 17:
        dealer.append(deste.pop())
        kartlari_yaz("Dealer", dealer)

    oyuncu_skor = kart_degeri(oyuncu)
    dealer_skor = kart_degeri(dealer)

    if dealer_skor > 21:
        print("Dealer 21'i geçti. Kazandın!")
    elif oyuncu_skor > dealer_skor:
        print("Kazandın!")
    elif oyuncu_skor < dealer_skor:
        print("Kaybettin!")
    else:
        print("Berabere!")


if __name__ == "__main__":
    oyun()
