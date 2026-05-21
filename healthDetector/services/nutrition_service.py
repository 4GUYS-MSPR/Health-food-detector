import requests
import torch

def get_nutrition(nom_aliment: str):
    """Cherche l'aliment sur Open Food Facts et renvoie ses données nutritionnelles"""
    url = f"https://fr.openfoodfacts.org/cgi/search.pl"
    
    parametres = {
        "search_terms": nom_aliment,
        "search_simple": 1,
        "action": "process",
        "json": 1,
        "page_size": 1 
    }
    
    try:
        reponse = requests.get(url, params=parametres, timeout=5)
        donnees = reponse.json()
        
        if donnees.get("products"):
            produit = donnees["products"][0]
            nutriments = produit.get("nutriments", {})
            
            return {
                "nom_produit": produit.get("product_name_fr", produit.get("product_name", nom_aliment)),
                "nutriscore": produit.get("nutriscore_grade", "Inconnu").upper(),
                "calories_100g": nutriments.get("energy-kcal_100g", "N/C"),
                "proteines_100g": nutriments.get("proteins_100g", "N/C"),
                "glucides_100g": nutriments.get("carbohydrates_100g", "N/C"),
                "lipides_100g": nutriments.get("fat_100g", "N/C"),
                "sucres_100g": nutriments.get("sugars_100g", "N/C")
            }
    except Exception as e:
        print(f"Erreur Open Food Facts: {e}")
        
    return {"message": "Aucune donnée nutritionnelle trouvée pour cet aliment."}


