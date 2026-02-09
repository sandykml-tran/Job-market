import requests

client_id = "PAR_jobmarketde_acf92e443be93a4886f63d579352bcd703600cb65b25ed6fb460f5daa9444f10"
client_secret = "333d1d55c8b12afd86f189e4bde30bd4b1e1765b594f19f365df9264b10c7ecf"

# URL d'authentification OAuth2 France Travail
token_url = "https://entreprise.francetravail.fr/connexion/oauth2/access_token?realm=/partenaire"

data = {
    "grant_type": "client_credentials",
    "client_id": client_id,
    "client_secret": client_secret,
    # possible scope spécifique selon l'API
    "scope": "o2dsoffre api_offresdemploiv2"
}

response = requests.post(token_url, data=data)
auth = response.json()
token = auth.get("access_token")

print("Token:", token)
