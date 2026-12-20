# app.py : le point d'entr+¬e GÇö cr+¬e l'application et assemble Mod+¿le, Vue et Contr+¦leur
import os
import socket

from flask import Flask

from controllers.admin_controller import admin_bp               # le CONTR+öLEUR de l'espace administrateur
from controllers.attestation_controller import attestation_bp   # le CONTR+öLEUR des attestations
from extensions import csrf, limiter                            # les protections

app = Flask(__name__, template_folder="views")   # les VUES sont rang+¬es dans views/
app.secret_key = os.environ["SECRET_KEY"]        # faille 3 : la cl+¬ vient du fichier .env, jamais du code
csrf.init_app(app)                               # faille 6 : protection CSRF sur tous les formulaires
limiter.init_app(app)                            # faille 5 : limitation du nombre d'essais
app.register_blueprint(attestation_bp)           # branche les routes du contr+¦leur
app.register_blueprint(admin_bp)                 # branche les routes /admin


# --- Informations affich+¬es en bas de chaque page ---
@app.context_processor
def infos():
    return {"version": os.getenv("APP_VERSION", "dev"), "machine": socket.gethostname()}


# --- Bonus : en-t+¬tes de s+¬curit+¬ envoy+¬s avec chaque r+¬ponse (signal+¬s par ZAP) ---
@app.after_request
def entetes_securite(reponse):
    reponse.headers["X-Content-Type-Options"] = "nosniff"        # le navigateur ne devine pas le type du fichier
    reponse.headers["X-Frame-Options"] = "DENY"                  # interdit d'afficher la page dans un cadre (iframe)
    reponse.headers["Content-Security-Policy"] = "default-src 'self'; style-src 'self' 'unsafe-inline'"  # seulement nos propres ressources
    return reponse

# faille 4 : plus de app.run(debug=True) ; le conteneur d+¬marre avec Gunicorn (voir le Dockerfile)
