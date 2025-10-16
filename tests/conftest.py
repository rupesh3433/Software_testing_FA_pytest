import pytest
from app import app as flask_app
from unittest.mock import MagicMock

# ------------------------------
# Flask test client
# ------------------------------
@pytest.fixture
def client():
    flask_app.config['TESTING'] = True
    flask_app.config['WTF_CSRF_ENABLED'] = False
    with flask_app.test_client() as client:
        yield client

# ------------------------------
# Dummy auth header
# ------------------------------
@pytest.fixture
def auth_headers():
    return {"Authorization": "Bearer dummy_token", "Content-Type": "application/json"}

# ------------------------------
# Auto-mock JWT and DynamoDB tables
# ------------------------------
@pytest.fixture(autouse=True)
def mock_jwt_and_tables(monkeypatch):
    import app  # Patch objects in the app namespace

    # Patch the exact decode used by your token decorator
    def fake_decode(token, key=None, algorithms=None):
        return {"user_id": "test-user-id"}

    # This is critical: patch where decode is **used**, not imported globally
    monkeypatch.setattr(app, "jwt", type("jwt", (), {"decode": fake_decode}))

    # Fake user payload for users_table
    fake_user = {"UserID": "test-user-id", "Email": "testuser@example.com", "name": "Test User"}

    def make_table_mock():
        table_mock = MagicMock()
        table_mock.get_item.return_value = {"Item": fake_user}
        table_mock.scan.return_value = {"Items": [fake_user]}
        table_mock.put_item.return_value = {}
        return table_mock

    # Patch all DynamoDB tables
    app.users_table = make_table_mock()
    app.groups_table = make_table_mock()
    app.expenses_table = make_table_mock()
    app.transactions_table = make_table_mock()
    app.chats_table = make_table_mock()
