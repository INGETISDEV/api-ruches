SITES = [
    {"id": "SN-CASA", "nom": "Ziguinchor", "pays": "Sénégal",       "climat": "soudano-sahélien"},
    {"id": "SN-BIGN", "nom": "Bignona",    "pays": "Sénégal",       "climat": "soudano-sahélien"},
    {"id": "SN-KOLD", "nom": "Kolda",      "pays": "Sénégal",       "climat": "soudano-sahélien"},
    {"id": "CI-MAN",  "nom": "Man",        "pays": "Côte d'Ivoire", "climat": "tropical humide"},
]

RUCHES = [
    # Site : Ziguinchor (SN-CASA)
    {"id": "SN-CASA-014", "id_site": "SN-CASA", "cooperative": "Coop. Kassoumay",
     "latitude_ref": 12.5833, "longitude_ref": -16.2833, "statut": "active", "poids_kg": 34.2},
    {"id": "SN-CASA-015", "id_site": "SN-CASA", "cooperative": "Coop. Kassoumay",
     "latitude_ref": 12.5841, "longitude_ref": -16.2827, "statut": "active", "poids_kg": 29.8},
    {"id": "SN-CASA-016", "id_site": "SN-CASA", "cooperative": "Coop. Kassoumay",
     "latitude_ref": 12.5850, "longitude_ref": -16.2819, "statut": "active", "poids_kg": 32.5},
    {"id": "SN-CASA-017", "id_site": "SN-CASA", "cooperative": "Coop. Kassoumay",
     "latitude_ref": 12.5827, "longitude_ref": -16.2840, "statut": "active", "poids_kg": 27.9},
    {"id": "SN-CASA-018", "id_site": "SN-CASA", "cooperative": "Coop. Kassoumay",
     "latitude_ref": 12.5860, "longitude_ref": -16.2820, "statut": "active", "poids_kg": 36.1},

    # Site : Bignona (SN-BIGN)
    {"id": "SN-BIGN-001", "id_site": "SN-BIGN", "cooperative": "Coop. Fogny",
     "latitude_ref": 12.8100, "longitude_ref": -16.2300, "statut": "active", "poids_kg": 31.5},
    {"id": "SN-BIGN-002", "id_site": "SN-BIGN", "cooperative": "Coop. Fogny",
     "latitude_ref": 12.8110, "longitude_ref": -16.2290, "statut": "active", "poids_kg": 28.7},
    {"id": "SN-BIGN-003", "id_site": "SN-BIGN", "cooperative": "Coop. Fogny",
     "latitude_ref": 12.8090, "longitude_ref": -16.2310, "statut": "active", "poids_kg": 35.4},
    {"id": "SN-BIGN-004", "id_site": "SN-BIGN", "cooperative": "Coop. Fogny",
     "latitude_ref": 12.8120, "longitude_ref": -16.2320, "statut": "active", "poids_kg": 26.8},
    {"id": "SN-BIGN-005", "id_site": "SN-BIGN", "cooperative": "Coop. Fogny",
     "latitude_ref": 12.8080, "longitude_ref": -16.2280, "statut": "active", "poids_kg": 33.6},

    # Site : Kolda (SN-KOLD)
    {"id": "SN-KOLD-001", "id_site": "SN-KOLD", "cooperative": "Coop. Fouladou",
     "latitude_ref": 12.8900, "longitude_ref": -14.9400, "statut": "active", "poids_kg": 30.4},
    {"id": "SN-KOLD-002", "id_site": "SN-KOLD", "cooperative": "Coop. Fouladou",
     "latitude_ref": 12.8910, "longitude_ref": -14.9390, "statut": "active", "poids_kg": 37.2},
    {"id": "SN-KOLD-003", "id_site": "SN-KOLD", "cooperative": "Coop. Fouladou",
     "latitude_ref": 12.8890, "longitude_ref": -14.9410, "statut": "active", "poids_kg": 33.1},
    {"id": "SN-KOLD-004", "id_site": "SN-KOLD", "cooperative": "Coop. Fouladou",
     "latitude_ref": 12.8920, "longitude_ref": -14.9420, "statut": "active", "poids_kg": 25.9},
    {"id": "SN-KOLD-005", "id_site": "SN-KOLD", "cooperative": "Coop. Fouladou",
     "latitude_ref": 12.8880, "longitude_ref": -14.9380, "statut": "active", "poids_kg": 35.8},

    # Site : Man (CI-MAN)
    {"id": "CI-MAN-001", "id_site": "CI-MAN", "cooperative": "Coop. Tonkpi",
     "latitude_ref": 7.4100, "longitude_ref": -7.5500, "statut": "active", "poids_kg": 38.6},
    {"id": "CI-MAN-002", "id_site": "CI-MAN", "cooperative": "Coop. Tonkpi",
     "latitude_ref": 7.4110, "longitude_ref": -7.5490, "statut": "active", "poids_kg": 42.3},
    {"id": "CI-MAN-003", "id_site": "CI-MAN", "cooperative": "Coop. Tonkpi",
     "latitude_ref": 7.4090, "longitude_ref": -7.5510, "statut": "active", "poids_kg": 34.7},
    {"id": "CI-MAN-004", "id_site": "CI-MAN", "cooperative": "Coop. Tonkpi",
     "latitude_ref": 7.4120, "longitude_ref": -7.5520, "statut": "active", "poids_kg": 29.5},
    {"id": "CI-MAN-005", "id_site": "CI-MAN", "cooperative": "Coop. Tonkpi",
     "latitude_ref": 7.4080, "longitude_ref": -7.5480, "statut": "active", "poids_kg": 40.1},
]

MESURES = [
    {
        "id": 1,
        "id_ruche": "SN-CASA-014",
        "horodatage": "2026-12-14T08:00:00Z",
        "temperature_c": 34.5,
        "humidite_pct": 61.0,
        "poids_kg": 34.2,
        "batterie_pct": 92,
        "frequence_hz": 240.0,
    },
    {
        "id": 2,
        "id_ruche": "SN-BIGN-001",
        "horodatage": "2026-12-14T08:15:00Z",
        "temperature_c": 35.1,
        "humidite_pct": 58.5,
        "poids_kg": 31.5,
        "batterie_pct": 85,
        "frequence_hz": 255.0,
    },
    {
        "id": 3,
        "id_ruche": "CI-MAN-001",
        "horodatage": "2026-12-14T08:30:00Z",
        "temperature_c": 33.9,
        "humidite_pct": 74.2,
        "poids_kg": 38.6,
        "batterie_pct": 79,
        "frequence_hz": 230.0,
    },
]

ALERTES: list[dict] = []


def trouver_site(site_id: str) -> dict | None:
    return next((s for s in SITES if s["id"] == site_id), None)


def trouver_ruche(ruche_id: str) -> dict | None:
    return next((r for r in RUCHES if r["id"] == ruche_id), None)


def trouver_mesure(mesure_id: int) -> dict | None:
    return next((m for m in MESURES if m["id"] == mesure_id), None)


def mesures_ruche(ruche_id: str) -> list[dict]:
    """Renvoie toutes les mesures d'une ruche triées par horodatage croissant."""
    return sorted(
        (m for m in MESURES if m["id_ruche"] == ruche_id),
        key=lambda m: m["horodatage"],
    )


def derniere_mesure(ruche_id: str) -> dict | None:
    """Renvoie la mesure la plus récente d'une ruche (ou None)."""
    mesures = mesures_ruche(ruche_id)
    return mesures[-1] if mesures else None


def mesure_precedente(ruche_id: str) -> dict | None:
    """Renvoie l'avant-dernière mesure d'une ruche (ou None si moins de 2 mesures)."""
    mesures = mesures_ruche(ruche_id)
    return mesures[-2] if len(mesures) >= 2 else None