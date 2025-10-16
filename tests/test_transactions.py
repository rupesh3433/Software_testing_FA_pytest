

from unittest.mock import patch

def test_create_transaction_missing_fields(client, auth_headers):
    rv = client.post('/api/transactions', headers=auth_headers, json={})
    assert rv.status_code == 400

def test_get_transaction_invalid(client, auth_headers):
    with patch("app.transactions_table.get_item") as mock_get_item:
        mock_get_item.return_value = {}  # simulate transaction not found
        rv = client.get('/api/transactions/nonexistent-id', headers=auth_headers)
        assert rv.status_code == 404


