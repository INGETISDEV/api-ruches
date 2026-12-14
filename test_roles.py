import unittest

from fastapi.testclient import TestClient

from app.donnees import RUCHES, SITES
from app.main import app


class TestRoles(unittest.TestCase):
    def setUp(self):
        self.client = TestClient(app)
        self.addCleanup(self.client.close)
        for liste in (RUCHES, SITES):
            self.addCleanup(liste.__setitem__, slice(None), liste.copy())

    def verifier_acces(self, methode, url, role, statut, fiche=None):
        for valeur in (None, "visiteur", "admin", "apiculteur"):
            if valeur == role:
                continue
            with self.subTest(role=valeur):
                avant = (RUCHES.copy(), SITES.copy())
                headers = {"X-Role": valeur} if valeur else {}
                rep = self.client.request(methode, url, headers=headers, json=fiche)
                self.assertEqual(rep.status_code, 403)
                self.assertEqual((RUCHES, SITES), avant)
        rep = self.client.request(methode, url, headers={"X-Role": role}, json=fiche)
        self.assertEqual(rep.status_code, statut, rep.text)

    def test_creation_ruche(self):
        fiche = RUCHES[0].model_dump(mode="json")
        fiche["id"] = "SN-CASA-999"
        self.verifier_acces("POST", "/ruches", "apiculteur", 201, fiche)
        self.assertEqual(RUCHES[-1].id, fiche["id"])

    def test_creation_site(self):
        fiche = SITES[0].model_dump()
        fiche["id"] = "FR-TEST"
        self.verifier_acces("POST", "/sites", "admin", 201, fiche)
        self.assertEqual(SITES[-1].id, fiche["id"])

    def test_suppression_site(self):
        site = SITES[0]
        self.verifier_acces("DELETE", f"/sites/{site.id}", "admin", 204)
        self.assertNotIn(site, SITES)
