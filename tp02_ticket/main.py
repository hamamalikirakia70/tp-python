# TP02 - Ticket de caisse
NOM_BOUTIQUE = "ALIMENTATION AL BARAKA"
TAUX_REMISE = 5  # en pourcentage

# Partie A : saisie
client = " ".join(input("Nom du client : ").split()).title()
article = " ".join(input("Article : ").split()).upper()
prix = int(input("Prix unitaire (FCFA) : "))
quantite = 6(input("Quantité : "))

# Partie B : calculs
brut = prix * quantite
# // donne la division entière : la remise est un nombre entier de francs
remise = brut * TAUX_REMISE // 100
net = brut - remise

# Partie C : affichage (largeur 36)
def fcfa(n):
    return f"{n:,}".replace(",", " ") + " FCFA"

print("=" * 36)
print(f"{NOM_BOUTIQUE:^36}")
print("=" * 36)
print(f"Client : {client}")
print("-" * 36)
print(f"{'Article':<16}: {article:>18}")
print(f"{'Prix unitaire':<16}: {fcfa(prix):>18}")
print(f"{'Quantité':<16}: {quantite:>18}")
print(f"{'Montant brut':<16}: {fcfa(brut):>18}")
print(f"{'Remise (' + str(TAUX_REMISE) + ' %)':<16}: {fcfa(remise):>18}")
print("-" * 36)
print(f"{'NET À PAYER':<16}: {fcfa(net):>18}")
print("=" * 36)
print("Jazakoumoullahou Khayran !".center(36))
