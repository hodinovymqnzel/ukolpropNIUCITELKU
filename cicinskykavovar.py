mince = [1, 2, 5, 10, 20, 50]

while True:
    celek = 0
    vracet = 0

    print("Výběr pitíček: ")
    print("1. Espresso - 32kč")
    print("2. Cappuccino - 45kč")
    print("3. Latte - 57kč")
    print("4. Horká čokoláda - 41kč")

    while True:
        penize = int(input("Vlož penízky nebo napiš 0 pro vybrání pitíčka: "))

        if penize in mince:
            celek += penize
            print("Vloženo celkem:", celek, "kč")
        elif penize == 0:
            break
        else:
            print("To neni mincička")


    while True:
        print("V peněžence máte:", celek, "kč")
        druh = int(input("Zadejte číslo nápoje: "))

        cena = 0
        nazev = ""

        match druh:
            case 1:
                cena, nazev = 32, "Espresso"
            case 2:
                cena, nazev = 45, "Cappuccino"
            case 3:
                cena, nazev = 57, "Latte"
            case 4:
                cena, nazev = 41, "Horká čokoláda"
            case 0:
                print("Storno, Vracím:", celek, "kč")
                vracet = celek
                break
            case _:
                print("To není k mání")
                continue

        if celek < cena:
            print("Nedostatek penězků! Chybí ti ještě:", cena - celek, "kč")
            doplatek = int(input("Hoď tam ještě minci nebo 0 pro zrušení: "))
            if doplatek in mince:
                celek += doplatek
                continue
            else:
                continue
        else:
            vracet = celek - cena
            print("Připravuje se Vám", nazev, ":)")
            break

    if vracet > 0:
        print("Vracím drobné ve výši:", vracet, "kč")
        while vracet > 0:
            match vracet:
                case v if v >= 50:
                    print("Vráceno 50kč")
                    vracet -= 50
                case v if v >= 20:
                    print("Vráceno 20kč")
                    vracet -= 20
                case v if v >= 10:
                    print("Vráceno 10kč")
                    vracet -= 10
                case v if v >= 5:
                    print("Vráceno 5kč")
                    vracet -= 5
                case v if v >= 2:
                    print("Vráceno 2kč")
                    vracet -= 2
                case _:
                    print("Vráceno 1kč")
                    vracet -= 1

    print("Hotovo! Dobrou chuť.")