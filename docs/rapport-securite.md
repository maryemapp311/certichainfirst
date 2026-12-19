## Partie 8 – Comparaison avant / après

| Outil   | Avant                               | Après                                                   |
|---------|-------------------------------------|---------------------------------------------------------|
| Bandit  | 4 alertes (High 1, Medium 1, Low 2) | No issues identified                                    |
| Semgrep | 13 findings                         | 12 findings : configuration (Dockerfile, k8s, pipeline) |
| ZAP     | Medium 3 · Low 6 · Info 3           | Medium 2 · Low 5 · Info 4                               |

| Faille                         | Avant                        | Après                          | Commit  |
|--------------------------------|------------------------------|--------------------------------|---------|
| 1 – XSS                        | Script exécuté               | Texte échappé                  | f581187 |
| 2 – Suppression sans connexion | CC-2026-0001 supprimée       | 405 Method Not Allowed         | f581187 |
| 3 – Secrets dans le code       | admin123 et dev dans le code | Dans .env, hors de Git         | f581187 |
| 4 – Mode debug                 | Werkzeug, Debugger PIN       | Gunicorn                       | f581187 |
| 5 – Essais illimités           | 11 essais sans blocage       | 429 au 6e essai                | f581187 |
| 6 – Pas de jeton CSRF          | Formulaires sans jeton       | Jeton présent, 400 sans jeton  | f581187 |

Restent pour le TP 4 : conteneur en root, sécurité des Pods Kubernetes, épinglage des actions GitHub.
