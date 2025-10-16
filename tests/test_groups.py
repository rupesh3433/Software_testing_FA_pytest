import json
from unittest.mock import MagicMock

def test_create_group_missing_name(client, auth_headers):
    rv = client.post('/api/groups', headers=auth_headers, json={})
    assert rv.status_code == 400
    assert 'error' in rv.json

def test_get_all_groups(client, auth_headers, monkeypatch):
    # Mock groups_table.scan to simulate empty table (or real behavior)
    mock_groups_table = MagicMock()
    mock_groups_table.scan.return_value = {"Items": []}  # No groups
    monkeypatch.setattr("app.groups_table", mock_groups_table)

    rv = client.get('/api/groups', headers=auth_headers)
    assert rv.status_code == 200 or rv.status_code == 404

def test_get_group_invalid(client, auth_headers, monkeypatch):
    # Mock groups_table.get_item to simulate group not found
    mock_groups_table = MagicMock()
    mock_groups_table.get_item.return_value = {}  # No "Item" => 404
    monkeypatch.setattr("app.groups_table", mock_groups_table)

    rv = client.get('/api/groups/nonexistent-id', headers=auth_headers)
    assert rv.status_code == 404
