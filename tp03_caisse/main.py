# TP - Caisse avec boucle, remise et mode de paiement
SEUIL_REMISE_1 = 50000
TAUX_REMISE_1 = 10
SEUIL_REMISE_2 = 20000
TAUX_REMISE_2 = 5
TAUX_FRAIS_MOBILE = 1

total = 0
nombre = 0

# Partie A : saisie en boucle (on s'arrête sur un nom vide)
while True:
    nom = input("Nom de l'article (vide pour terminer) : ").strip()
    if nom == "":
        break
    prix = int(input("Prix unitaire (FCFA) : "))
    quantite = int(input("Quantité : "))
    if prix <= 0 or quantite <= 0:
        print("Prix ou quantité invalide : article ignoré.")
        continue
    montant = prix * quantite
    total += montant
    nombre += 1
    print(f"{nom:<15}{quantite:>4} x {prix:>8} = {montant:>10} FCFA")

# Question 2 : aucun article saisi
if nombre == 0:
    print("Aucun article saisi.")
    raise SystemExit

# Partie B : remise
if total >= SEUIL_REMISE_1:
    remise = total * TAUX_REMISE_1 // 100
elif total >= SEUIL_REMISE_2:
    remise = total * TAUX_REMISE_2 // 100
else:
    remise = 0
net = total - remise

# Partie C : mode de paiement
while True:
    mode = input("Paiement (E espèces, M mobile, C crédit) : ").strip().upper()
    if mode in ("E", "M", "C"):
        break
    print("Réponse invalide.")

frais = 0
match mode:
    case "E":
        pass
    case "M":
        frais = net * TAUX_FRAIS_MOBILE // 100
    case "C":
        print("Le montant est inscrit au cahier du client.")

a_payer = net + frais

print("=" * 36)
print(f"{'Nombre d articles':<20}: {nombre:>13}")
print(f"{'Montant brut':<20}: {total:>9} FCFA")
print(f"{'Remise':<20}: {remise:>9} FCFA")
print(f"{'Frais':<20}: {frais:>9} FCFA")
print(f"{'NET À PAYER':<20}: {a_payer:>9} FCFA")
print("=" * 36)
