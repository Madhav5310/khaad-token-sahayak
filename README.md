# Khaad Token Sahayak

A small Python program that helps farmers in Madhya Pradesh with the
e-Vikas fertiliser token system.

## The problem

In Madhya Pradesh, fertiliser is given through an online token on the
e-Vikas portal (evikas.mpkrishi.mp.gov.in). Token booking opens at
10 AM every day, stock is updated between 9:30 and 10 AM, and each
centre can give only about 300 tokens a day. Stock finishes fast.

A village farmer often does not know:

- How many bags he can get for his land and crop
- When exactly to be ready with his phone and OTP
- Which nearby shop to choose
- Where fertiliser was actually available today

Earlier, farmers stood in long lines outside societies and often came
back empty-handed. The token system removed the line, but the
information problem is still there. This program tries to help with
that part.

## What it does

1. **Urea estimator** — Enter land (in hectares) and crop. The program
   estimates urea bags for the season, based on the ICAR fertiliser
   recommendation. For wheat this is about 120 kg nitrogen per
   hectare, which comes to roughly 5 bags of urea per hectare
   (about 4.7 bags with DAP, about 5.8 bags with SSP).
2. **Monthly limit check** — One farmer can take at most 50 bags in a
   month, all fertilisers combined. Bags already taken this month are
   deducted, and the program tells how many are left.
3. **Extra facility note** — Under e-Vikas 2.0, a farmer can take 25%
   extra fertiliser at the first booking and another 25% after
   7 days. The program reminds about this.
4. **Nearby shops** — A list of shops near Jansur, Kantaphod and
   Kannod in Dewas district, nearest first.
5. **Token timing** — Tells when the next 10 AM booking opens and
   reminds to keep the phone and OTP ready at 9:45 AM.
6. **Step-by-step guide** — How to book a token on the portal,
   explained in simple Hindi (Hinglish).
7. **Village board** — Farmers can write where fertiliser was
   available and where it was not. Reports are saved in a local file,
   `gaon_board.json`. Since shop-wise stock is not public, village
   news is the most useful information.

## How to run

You need Python 3. No extra library is needed.

```
python main.py
```

Then choose from the menu by typing a number.

## Honest limits

- The bag calculation is an **estimate**. The final limit is decided
  by the portal, based on land records in the AgriStack Farmer ID,
  the crop entered, and fertiliser already taken this season.
- Shop-wise live stock is **not public**. The government does not
  share it outside the login, and even inside the login the stock
  quantity is not shown. So this program never claims live stock.
- This program does not book tokens and does not ask for any OTP,
  Aadhaar number or password. Token booking is done by the farmer
  himself on the official portal.

## Why this was made

I am from a farming family in Jansur village, Dewas district. I saw
the trouble my own family faced with the token system — not knowing
how many bags we would get, or where. This is my attempt to make
that part easier, first for my home, then for my village.

## Future work

- Reminder message every morning at 9:45 AM
- More crops and fertilisers in the estimator
- Village board shared on WhatsApp for the whole village
- Shop lists for more villages
