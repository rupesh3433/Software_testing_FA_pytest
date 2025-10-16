import pytest
from unittest.mock import MagicMock

def test_create_expense_missing_data(client, auth_headers):
    rv = client.post('/api/expenses', headers=auth_headers, json={})
    assert rv.status_code == 400

def test_get_expenses_group_invalid(client, auth_headers, monkeypatch):
    # Mock groups_table.get_item to simulate "group not found"
    mock_groups_table = MagicMock()
    mock_groups_table.get_item.return_value = {}  # No "Item" means group not found
    monkeypatch.setattr("app.groups_table", mock_groups_table)

    rv = client.get('/api/expenses/group/invalid-group-id', headers=auth_headers)
    assert rv.status_code == 404
