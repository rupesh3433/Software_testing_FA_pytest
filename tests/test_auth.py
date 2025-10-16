import json

def test_index(client):
    rv = client.get('/')
    assert rv.status_code == 200
    assert 'message' in rv.json

def test_health_check(client):
    rv = client.get('/health')
    assert rv.status_code == 200
    assert rv.json['status'] == 'ok'

def test_logout_no_token(client):
    rv = client.post('/api/logout')
    assert rv.status_code == 401
    assert rv.json['message'] == 'Token is missing'
