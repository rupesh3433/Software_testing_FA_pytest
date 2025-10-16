def test_get_chats_missing_group(client, auth_headers):
    rv = client.get('/api/chats', headers=auth_headers)
    assert rv.status_code == 400
    assert 'error' in rv.json
