"""Tests for the Launch Map endpoints: GET /sites and GET /launches. They use the made-up sample table."""
from src.api.app import create_app
from src.common import SAMPLE_FILE


def get(url):
    response = create_app(clean_path=SAMPLE_FILE).test_client().get(url)
    assert response.status_code == 200
    return response.get_json()


def test_sites_have_a_position_and_counts():
    sites = get("/sites")["sites"]
    assert sum(site["launches"] for site in sites) == 30
    for key in ["name", "latitude", "longitude", "launches", "landed"]:
        assert key in sites[0]


def test_launches_have_the_agreed_fields():
    launches = get("/launches")["launches"]
    assert len(launches) == 30
    for key in ["date", "site", "orbit", "payload_mass_kg", "landed"]:
        assert key in launches[0]


def test_filter_by_site_and_orbit():
    everything = get("/launches")["launches"]
    site, orbit = everything[0]["site"], everything[0]["orbit"]
    assert all(row["site"] == site for row in get("/launches?site=" + site)["launches"])
    assert all(row["orbit"] == orbit for row in get("/launches?orbit=" + orbit)["launches"])
