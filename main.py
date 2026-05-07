class Hotel:
    def __init__(self, nomi, xonalar_soni):
        self.nomi = nomi
        self.xonalar_soni = xonalar_soni
        self.bron_xonalar = []

    def xona_bron_qil(self, xona_nomi, mijoz_ismi):
        if len(self.bron_xonalar) < self.xonalar_soni:
            self.bron_xonalar.append((xona_nomi, mijoz_ismi))
            print(f"Xona {xona_nomi} mijoz {mijoz_ismi} ga bron qilindi")
        else:
            print("Barcha xonalar bron qilingan")

    def xona_bronni_bekor_qil(self, xona_nomi, mijoz_ismi):
        for xona in self.bron_xonalar:
            if xona[0] == xona_nomi and xona[1] == mijoz_ismi:
                self.bron_xonalar.remove(xona)
                print(f"Xona {xona_nomi} mijoz {mijoz_ismi} ga bronni bekor qilindi")
                return
        print("Bunday bron topilmadi")

    def bron_qilingan_xonalar(self):
        for xona in self.bron_xonalar:
            print(f"Xona {xona[0]} mijoz {xona[1]} ga bron qilingan")


class Mijoz:
    def __init__(self, ismi, familyasi, telefon_raqami):
        self.ismi = ismi
        self.familyasi = familyasi
        self.telefon_raqami = telefon_raqami

    def mijoz_malumotlari(self):
        print(f"Ismi: {self.ismi}")
        print(f"Familyasi: {self.familyasi}")
        print(f"Telefon raqami: {self.telefon_raqami}")


def asosiy():
    hotel = Hotel("Sulton", 10)
    while True:
        print("1. Xona bron qilish")
        print("2. Xona bronni bekor qilish")
        print("3. Bron qilingan xonalar")
        print("4. Mijoz malumotlari")
        print("5. Chiqish")
        tanlov = input("Tanlovni kiriting: ")
        if tanlov == "1":
            xona_nomi = input("Xona nomi: ")
            mijoz_ismi = input("Mijoz ismi: ")
            hotel.xona_bron_qil(xona_nomi, mijoz_ismi)
        elif tanlov == "2":
            xona_nomi = input("Xona nomi: ")
            mijoz_ismi = input("Mijoz ismi: ")
            hotel.xona_bronni_bekor_qil(xona_nomi, mijoz_ismi)
        elif tanlov == "3":
            hotel.bron_qilingan_xonalar()
        elif tanlov == "4":
            ismi = input("Mijoz ismi: ")
            familyasi = input("Mijoz familyasi: ")
            telefon_raqami = input("Mijoz telefon raqami: ")
            mijoz = Mijoz(ismi, familyasi, telefon_raqami)
            mijoz.mijoz_malumotlari()
        elif tanlov == "5":
            break
        else:
            print("Noto'g'ri tanlov")


asosiy()