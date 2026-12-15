# api-ruches
https://github.com/INGETISDEV/api-ruches.git

## J1 — À rendre (14/12)
- **QUESTION 1 :** Créer une dépendance (`verifier_apiculteur`) qui permet uniquement à l'apiculteur de créer une ruche (`POST /ruches`).
- **Question 2 & 3 :** Dépendances (`verifier_admin`) qui permettent uniquement à l'administrateur de créer (`POST /sites`) et de supprimer (`DELETE /sites/{id_site}`) un site.

## J2 — À rendre (15/12) : QueenBee — Température et erreurs
- **Variation de température (tâche de fond) :** Si la température d'une ruche baisse ou augmente de plus de 10 °C, une erreur est déclenchée et l'analyse se fait en tâche de fond (`BackgroundTasks`).
- **Alerte température :** Créer une alerte précisant de combien la température a augmenté ou baissé.
- **Erreur de température :** Créer l'exception correspondante (`VariationTemperatureErreur`) et la gérer.
- **Site introuvable :** Créer une exception dédiée (`SiteIntrouvable`) et l'utiliser.
- **Filtre :** Permettre de n'afficher que les alertes de température (`GET /alertes?type=temperature` ou `GET /alertes?uniquement_temperature=true`).
- **Tests :** Prouver que tout ce qui précède fonctionne.
