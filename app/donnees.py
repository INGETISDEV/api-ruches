from app.modeles import Alerte, Mesure, RucheCreation, SiteCreation


# === J1 ===
def sites_de_depart() -> list[SiteCreation]:
    return [
        SiteCreation(id="SN-CASA", nom="Ziguinchor", pays="Sénégal", climat="soudano-sahélien"),
        SiteCreation(id="SN-BIGN", nom="Bignona", pays="Sénégal", climat="soudano-sahélien"),
        SiteCreation(id="SN-KOLD", nom="Kolda", pays="Sénégal", climat="soudano-sahélien"),
        SiteCreation(id="CI-MAN", nom="Man", pays="Côte d'Ivoire", climat="tropical humide"),
    ]


SITES: list[SiteCreation] = sites_de_depart()

MESURES: list[Mesure] = []


def ruches_de_depart() -> list[RucheCreation]:
    return [
        # Site : Ziguinchor (SN-CASA)
        RucheCreation(
            id="SN-CASA-014",
            id_site="SN-CASA",
            cooperative="Coop. Kassoumay",
            latitude_ref=12.5833,
            longitude_ref=-16.2833,
            statut="active",
            poids_kg=34.2,
        ),
        RucheCreation(
            id="SN-CASA-015",
            id_site="SN-CASA",
            cooperative="Coop. Kassoumay",
            latitude_ref=12.5841,
            longitude_ref=-16.2827,
            statut="active",
            poids_kg=29.8,
        ),
        RucheCreation(
            id="SN-CASA-016",
            id_site="SN-CASA",
            cooperative="Coop. Kassoumay",
            latitude_ref=12.5850,
            longitude_ref=-16.2819,
            statut="active",
            poids_kg=32.5,
        ),
        RucheCreation(
            id="SN-CASA-017",
            id_site="SN-CASA",
            cooperative="Coop. Kassoumay",
            latitude_ref=12.5827,
            longitude_ref=-16.2840,
            statut="active",
            poids_kg=27.9,
        ),
        RucheCreation(
            id="SN-CASA-018",
            id_site="SN-CASA",
            cooperative="Coop. Kassoumay",
            latitude_ref=12.5860,
            longitude_ref=-16.2820,
            statut="active",
            poids_kg=36.1,
        ),
        # Site : Bignona (SN-BIGN)
        RucheCreation(
            id="SN-BIGN-001",
            id_site="SN-BIGN",
            cooperative="Coop. Fogny",
            latitude_ref=12.8100,
            longitude_ref=-16.2300,
            statut="active",
            poids_kg=31.5,
        ),
        RucheCreation(
            id="SN-BIGN-002",
            id_site="SN-BIGN",
            cooperative="Coop. Fogny",
            latitude_ref=12.8110,
            longitude_ref=-16.2290,
            statut="active",
            poids_kg=28.7,
        ),
        RucheCreation(
            id="SN-BIGN-003",
            id_site="SN-BIGN",
            cooperative="Coop. Fogny",
            latitude_ref=12.8090,
            longitude_ref=-16.2310,
            statut="active",
            poids_kg=35.4,
        ),
        RucheCreation(
            id="SN-BIGN-004",
            id_site="SN-BIGN",
            cooperative="Coop. Fogny",
            latitude_ref=12.8120,
            longitude_ref=-16.2320,
            statut="active",
            poids_kg=26.8,
        ),
        RucheCreation(
            id="SN-BIGN-005",
            id_site="SN-BIGN",
            cooperative="Coop. Fogny",
            latitude_ref=12.8080,
            longitude_ref=-16.2280,
            statut="active",
            poids_kg=33.6,
        ),
        # Site : Kolda (SN-KOLD)
        RucheCreation(
            id="SN-KOLD-001",
            id_site="SN-KOLD",
            cooperative="Coop. Fouladou",
            latitude_ref=12.8900,
            longitude_ref=-14.9400,
            statut="active",
            poids_kg=30.4,
        ),
        RucheCreation(
            id="SN-KOLD-002",
            id_site="SN-KOLD",
            cooperative="Coop. Fouladou",
            latitude_ref=12.8910,
            longitude_ref=-14.9390,
            statut="active",
            poids_kg=37.2,
        ),
        RucheCreation(
            id="SN-KOLD-003",
            id_site="SN-KOLD",
            cooperative="Coop. Fouladou",
            latitude_ref=12.8890,
            longitude_ref=-14.9410,
            statut="active",
            poids_kg=33.1,
        ),
        RucheCreation(
            id="SN-KOLD-004",
            id_site="SN-KOLD",
            cooperative="Coop. Fouladou",
            latitude_ref=12.8920,
            longitude_ref=-14.9420,
            statut="active",
            poids_kg=25.9,
        ),
        RucheCreation(
            id="SN-KOLD-005",
            id_site="SN-KOLD",
            cooperative="Coop. Fouladou",
            latitude_ref=12.8880,
            longitude_ref=-14.9380,
            statut="active",
            poids_kg=35.8,
        ),
        # Site : Man (CI-MAN)
        RucheCreation(
            id="CI-MAN-001",
            id_site="CI-MAN",
            cooperative="Coop. Tonkpi",
            latitude_ref=7.4100,
            longitude_ref=-7.5500,
            statut="active",
            poids_kg=38.6,
        ),
        RucheCreation(
            id="CI-MAN-002",
            id_site="CI-MAN",
            cooperative="Coop. Tonkpi",
            latitude_ref=7.4110,
            longitude_ref=-7.5490,
            statut="active",
            poids_kg=42.3,
        ),
        RucheCreation(
            id="CI-MAN-003",
            id_site="CI-MAN",
            cooperative="Coop. Tonkpi",
            latitude_ref=7.4090,
            longitude_ref=-7.5510,
            statut="active",
            poids_kg=34.7,
        ),
        RucheCreation(
            id="CI-MAN-004",
            id_site="CI-MAN",
            cooperative="Coop. Tonkpi",
            latitude_ref=7.4120,
            longitude_ref=-7.5520,
            statut="active",
            poids_kg=29.5,
        ),
        RucheCreation(
            id="CI-MAN-005",
            id_site="CI-MAN",
            cooperative="Coop. Tonkpi",
            latitude_ref=7.4080,
            longitude_ref=-7.5480,
            statut="active",
            poids_kg=40.1,
        ),
    ]


RUCHES: list[RucheCreation] = ruches_de_depart()

# === J2 ===
ALERTES: list[Alerte] = []
ERREURS_TEMPERATURE: list[dict] = []


# === J1 ===
def trouver_ruche(id_ruche: str):
    for ruche in RUCHES:
        if ruche.id == id_ruche:
            return ruche
    return None


def trouver_site(id_site: str):
    for site in SITES:
        if site.id == id_site:
            return site
    return None


# === J2 ===
def mesure_precedente(mesure: Mesure):
    mesures_de_la_ruche = []
    for m in MESURES:
        if m.id_ruche == mesure.id_ruche:
            mesures_de_la_ruche.append(m)
    if len(mesures_de_la_ruche) < 2:
        return None
    return mesures_de_la_ruche[-2]
