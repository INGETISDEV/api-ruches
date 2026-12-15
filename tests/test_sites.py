import pytest

from tests.outils import client

FICHE_SITE = {"id": "FR-PAR", "nom": "Paris", "pays": "France", "climat": "tempéré"}


@pytest.mark.parametrize("headers", [{}, {"X-Role": "apiculteur"}, {"X-Role": "visiteur"}])
def test_modification_site_refusee_sans_role_admin(headers):
    assert client.post("/sites", json=FICHE_SITE, headers=headers).status_code == 403
    assert client.delete("/sites/SN-CASA", headers=headers).status_code == 403
    sites = {site["id"] for site in client.get("/sites").json()}
    assert "FR-PAR" not in sites
    assert "SN-CASA" in sites


def test_admin_peut_creer_et_supprimer_un_site():
    headers = {"X-Role": "admin"}
    creation = client.post("/sites", json=FICHE_SITE, headers=headers)
    assert creation.status_code == 201
    assert creation.json() == FICHE_SITE
    assert client.delete("/sites/FR-PAR", headers=headers).status_code == 204
    assert all(site["id"] != "FR-PAR" for site in client.get("/sites").json())
