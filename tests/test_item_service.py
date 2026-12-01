"""
Tests for the MultySell service layer.
Each test runs against a fresh temporary SQLite database.
Run with:  pytest
"""

import pytest

from db import database
from db.database import create_tables
from services import item_service as svc


@pytest.fixture(autouse=True)
def temp_db(tmp_path, monkeypatch):
    monkeypatch.setattr(database, "DB_PATH", tmp_path / "test.db")
    create_tables()


def add_sample_item(title="Nike hoodie", price=25.0):
    svc.add_item(title, "Nike", "Tops", "M", "Good", "Black", price, None)
    return svc.get_all_items()[-1][0]  # id of the newest item


def test_new_database_is_empty():
    assert svc.get_all_items() == []


def test_add_item_defaults_to_not_listed():
    item_id = add_sample_item()
    item = svc.get_item_by_id(item_id)

    assert item[1] == "Nike hoodie"
    assert item[7] == 25.0
    assert item[9] == "not listed"


def test_update_item_status():
    item_id = add_sample_item()
    svc.update_item_status(item_id, "listed")
    assert svc.get_item_by_id(item_id)[9] == "listed"


def test_mark_item_as_sold_records_price_and_platform():
    item_id = add_sample_item()
    svc.mark_item_as_sold(item_id, 30.0, "Vinted")
    item = svc.get_item_by_id(item_id)

    assert item[9] == "sold"
    assert item[11] == 30.0
    assert item[12] == "Vinted"


def test_update_item_field_changes_allowed_field():
    item_id = add_sample_item(price=25.0)
    svc.update_item_field(item_id, "price", 19.99)
    assert svc.get_item_by_id(item_id)[7] == 19.99


def test_update_item_field_rejects_unknown_column():
    item_id = add_sample_item()
    with pytest.raises(ValueError):
        svc.update_item_field(item_id, "price = 0; DROP TABLE items; --", 1)

    # Table and data are untouched
    assert svc.get_item_by_id(item_id)[7] == 25.0


def test_delete_item():
    keep_id = add_sample_item("Keep me")
    delete_id = add_sample_item("Delete me")

    svc.delete_item(delete_id)

    assert svc.get_item_by_id(delete_id) is None
    assert svc.get_item_by_id(keep_id) is not None


def test_get_item_by_id_returns_none_for_missing_item():
    assert svc.get_item_by_id(999) is None


def test_database_folder_is_created_automatically(tmp_path, monkeypatch):
    nested = tmp_path / "new" / "folder" / "multysell.db"
    monkeypatch.setattr(database, "DB_PATH", nested)
    create_tables()
    assert nested.exists()
