## Partie 6 – Alertes DAST avec OWASP ZAP 2.17.1 (avant correction)

Bilan : High 0 · Medium 3 · Low 6 · Informational 3

| Alerte ZAP                                         | Niveau        | Page(s)                    | Faille                   |
|----------------------------------------------------|---------------|----------------------------|--------------------------|
| Absence of Anti-CSRF Tokens                        | Medium        | /emettre, /admin/connexion | 6 – CSRF                 |
| Content Security Policy (CSP) Header Not Set       | Medium        | toutes                     | Bonus                    |
| Missing Anti-clickjacking Header                   | Medium        | toutes                     | Bonus                    |
| Server Leaks Version Information (Werkzeug/3.1.9)  | Low           | toutes                     | 4 – Debug                |
| X-Content-Type-Options Header Missing              | Low           | toutes                     | Bonus                    |
| Permissions Policy Header Not Set                  | Low           | toutes                     | Durcissement             |
| Cross-Origin-Embedder / Opener / Resource-Policy   | Low           | toutes                     | Durcissement             |
| Information Disclosure - Suspicious Comments       | Informational | toutes                     | Commentaire HTML visible |
| Non-Storable / Storable and Cacheable Content      | Informational | plusieurs                  | Information              |

## Bilan : qui trouve quoi ?

| Faille                         | Tests manuels | SAST (Semgrep, Bandit) | DAST (ZAP) |
|--------------------------------|---------------|------------------------|------------|
| 1 – XSS                        | Oui           | Oui                    | Non        |
| 2 – Suppression sans connexion | Oui           | Non                    | Non        |
| 3 – Secrets dans le code       | Oui           | Oui                    | Non        |
| 4 – Mode debug                 | Oui           | Oui                    | Oui        |
| 5 – Essais illimités           | Oui           | Non                    | Non        |
| 6 – Pas de jeton CSRF          | Non           | Non                    | Oui        |

Aucune méthode ne trouve tout : il faut les combiner.
