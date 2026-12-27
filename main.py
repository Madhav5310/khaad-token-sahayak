# Khaad Token Sahayak
# Madhya Pradesh ke kisaanon ke liye chhota sa sahayak.
#
# e-Vikas portal par khaad ka token roz subah 10 baje khulta hai
# aur stock jaldi khatm ho jata hai. Ye program hisab lagane,
# samay yaad rakhne aur gaon ki khabar ek jagah rakhne me
# madad karta hai.
#
# Ek baat saaf hai: dukaan par kitna stock hai, ye jaankari
# sarkar bahar nahi deti. Isliye ye program live stock ka
# daava nahi karta.

import json
import os
from datetime import datetime, timedelta

# Fasal ke hisab se urea ki andaz bori, per hectare.
# Ye ICAR ki sifarish par adharit andaz hai.
# Gehu me lagbhag 120 kg nitrogen per hectare chahiye.
# DAP ke saath urea kam lagti hai, SSP ke saath zyada,
# isliye gehu ka andaz 4.7 se 5.8 bori ke beech rehta hai.
UREA_PER_HECTARE = {
    "gehu": 5.0,
    "chana": 2.0,
    "sarso": 3.0,
    "makka": 6.0,
    "soybean": 1.0,
    "dhaan": 5.0,
}

# Ek mahine me ek kisaan sab khaad milakar
# 50 bori se zyada nahi le sakta. Pehle li hui
# khaad is seema me ginti hai.
MAHINA_SEEMA = 50

# Jansur ke aas-paas ki dukaanen, paas wali pehle.
# Ye wahi naam hain jo portal par dikhe the.
DUKAAN = [
    "Shree Balaji Traders, Kantaphod",
    "Kannod Marketing Society, Kannod",
    "Kheti Kisani Kendra, Dewas",
    "Chetan Traders, Dewas",
    "Yadav Traders, Mandi Gate Kannod",
    "Shree Ram Agro, Pipalkot",
]

PORTAL = "evikas.mpkrishi.mp.gov.in"

# Gaon board ki file, isi folder me banti hai.
BOARD_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                          "gaon_board.json")


def urea_andaz(hectare, fasal):
    """Zameen aur fasal se urea ki andaz bori gin kar deta hai.

    Asal seema portal tay karta hai. Ye sirf andaz hai,
    taaki kisaan ko pehle se andaaza rahe.
    """
    per_hectare = UREA_PER_HECTARE.get(fasal.strip().lower())
    if per_hectare is None:
        return None
    return round(hectare * per_hectare)


def hisab():
    """Urea ka hisab lagata hai, mahine ki seema ke saath."""
    print()
    print("--- Urea ka hisab ---")
    print("Fasal chun sakte ho:", ", ".join(UREA_PER_HECTARE))

    try:
        hectare = float(input("Zameen kitni hai (hectare me)? "))
    except ValueError:
        print("Zameen sankhya me likho, jaise 2.5")
        return

    fasal = input("Fasal kaun si hai? ")
    bori = urea_andaz(hectare, fasal)

    if bori is None:
        print("Ye fasal list me nahi hai.")
        return

    print()
    print(f"Andaz: {bori} bori urea poore season ke liye.")
    print("Ye andaz hai, asal seema portal par dikhegi.")

    # Mahine ki seema aur pehle li khaad ka hisab
    try:
        pehle = int(input("Is mahine pehle kitni bori khaad le chuke ho? "))
    except ValueError:
        pehle = 0

    bachi = MAHINA_SEEMA - pehle
    if bachi < 0:
        bachi = 0

    print(f"Mahine ki seema {MAHINA_SEEMA} bori hai.")
    print(f"Is mahine ab {bachi} bori aur le sakte ho.")

    if bori > bachi:
        print(f"Matlab is mahine zyada se zyada {bachi} bori milegi,")
        print("baaki agle mahine lena hoga.")

    print()
    print("Ek suvidha aur hai: pehli booking par 25% extra")
    print("khaad mil sakti hai, aur 7 din baad phir 25% extra.")
    print("Portal par iska vikalp dikhta hai.")


def dukaan_list():
    """Nazdiki dukaanon ki list dikhata hai."""
    print()
    print("--- Nazdiki dukaanen (Jansur ke aas-paas) ---")
    for i, naam in enumerate(DUKAAN, start=1):
        print(f"{i}. {naam}")
    print()
    print("Dukaan par kitna stock hai, ye portal bahar nahi batata.")
    print("Token banate samay jo dukaan list me aaye, wahi chunna.")


def samay():
    """Token khulne ka samay aur yaad dilane ka samay batata hai."""
    abhi = datetime.now()
    aaj_das = abhi.replace(hour=10, minute=0, second=0, microsecond=0)

    print()
    print("--- Token ka samay ---")
    print("Stock subah 9:30 se 10 baje ke beech update hota hai.")
    print("Token booking roz subah 10 baje khulti hai.")
    print("Har dukaan par din ke lagbhag 300 token ki seema hai,")
    print("isliye 10 baje taiyaar rehna sabse zaroori hai.")
    print("Token lagbhag 3 din (72 ghante) chalta hai.")
    print()

    if abhi < aaj_das:
        bacha = aaj_das - abhi
        ghante = bacha.seconds // 3600
        minute = (bacha.seconds % 3600) // 60
        print(f"Aaj token khulne me {ghante} ghante {minute} minute bache hain.")
        print("9:45 par phone aur OTP ready rakh lena.")
    else:
        kal_das = aaj_das + timedelta(days=1)
        print("Aaj ka 10 baje wala samay nikal gaya.")
        print(f"Agla token kal subah 10 baje khulega ({kal_das.strftime('%d %B')}).")
        print("Kal 9:45 par phone aur OTP ready rakh lena.")
        print("Waise portal din me bhi khula rehta hai,")
        print("stock bacha ho to token ban sakta hai.")


def raasta():
    """Token banane ke kadam Hindi me samjhata hai."""
    print()
    print("--- Token kaise banayein ---")
    kadam = [
        f"Portal kholo: {PORTAL}",
        "Kisaan e-token login chuno.",
        "Registered mobile number daalo aur Verify dabao.",
        "Mobile par OTP aayega, wo daalo. OTP jaldi khatm hota hai,",
        "isliye phone haath me rakho.",
        "Apni zameen aur fasal ki jaankari dekho.",
        "Khaad chuno, jaise urea, aur bori ki sankhya daalo.",
        "Seema se zyada bori nahi milegi, portal khud rok dega.",
        "Nazdiki dukaan chuno.",
        "Token banao. QR code wala token milega, SMS bhi aayega.",
        "Token lagbhag 3 din chalta hai. Samay par dukaan jaakar",
        "QR code dikhao aur paisa dekar khaad le aao.",
    ]
    number = 1
    for line in kadam:
        if line.startswith("isliye") or line.startswith("QR code"):
            print("   ", line)
        else:
            print(f"{number}. {line}")
            number += 1

    print()
    print("Dhyaan dein:")
    print("- AgriStack Farmer ID bana hona chahiye.")
    print("- Mobile number Aadhaar se juda hona chahiye.")
    print("- OTP kisi ko mat batao, khud hi daalo.")


def board_padho():
    """Gaon board ki purani khabrein padhta hai."""
    if not os.path.exists(BOARD_FILE):
        return []
    try:
        with open(BOARD_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except (ValueError, OSError):
        return []


def board_likho(khabrein):
    with open(BOARD_FILE, "w", encoding="utf-8") as f:
        json.dump(khabrein, f, ensure_ascii=False, indent=2)


def gaon_board():
    """Gaon wale khud batayein kahan khaad mila, kahan nahi.

    Sarkari stock bahar nahi dikhta, isliye gaon ki khabar
    hi sabse kaam ki hai.
    """
    print()
    print("--- Gaon board ---")
    print("1. Khabar dekho")
    print("2. Khabar likho")
    chunaav = input("Kya karna hai (1/2)? ").strip()

    khabrein = board_padho()

    if chunaav == "1":
        if not khabrein:
            print("Abhi koi khabar nahi hai.")
            return
        print()
        for khabar in khabrein[-10:]:
            print(f"[{khabar['samay']}] {khabar['naam']}: {khabar['baat']}")

    elif chunaav == "2":
        naam = input("Tumhara naam? ").strip()
        baat = input("Khabar kya hai (kahan khaad mila ya nahi mila)? ").strip()
        if not naam or not baat:
            print("Naam aur khabar dono likho.")
            return
        khabrein.append({
            "naam": naam,
            "baat": baat,
            "samay": datetime.now().strftime("%d-%m-%Y %H:%M"),
        })
        board_likho(khabrein)
        print("Khabar board par lag gayi. Dhanyavaad.")

    else:
        print("1 ya 2 likho.")


def main():
    print("=" * 40)
    print("        Khaad Token Sahayak")
    print("=" * 40)
    print("Madhya Pradesh ke kisaanon ke liye.")
    print("Token roz subah 10 baje khulta hai.")

    while True:
        print()
        print("1. Urea ka hisab lagao")
        print("2. Nazdiki dukaanen dekho")
        print("3. Token ka samay jaano")
        print("4. Token banane ka raasta")
        print("5. Gaon board")
        print("6. Band karo")

        chunaav = input("Kya karna hai (1-6)? ").strip()

        if chunaav == "1":
            hisab()
        elif chunaav == "2":
            dukaan_list()
        elif chunaav == "3":
            samay()
        elif chunaav == "4":
            raasta()
        elif chunaav == "5":
            gaon_board()
        elif chunaav == "6":
            print("Dhanyavaad. Fasal achhi ho.")
            break
        else:
            print("1 se 6 ke beech ka number likho.")


if __name__ == "__main__":
    main()
