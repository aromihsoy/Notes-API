import pytest
from notes.models import Note




@pytest.mark.django_db
def test_unauthenticated_user_cannot_list_notes(api_client):
    response = api_client.get("/api/notes/")
    assert response.status_code == 401

def test_user_sees_only_own_notes(auth_client, user, other_user):
    Note.objects.create(owner=user, title="alice note")
    Note.objects.create(owner=other_user, title="bob note")

    response = auth_client.get("/api/notes/")

    assert response.status_code == 200
    assert response.data["count"] == 1
    assert response.data["results"][0]["title"] == "alice note"

def test_owner_is_set_automatically(auth_client, user, other_user):
    response = auth_client.post("/api/notes/", {
        "title": "my note",
        "owner": other_user.id,
    })

    assert response.status_code == 201
    note = Note.objects.get(id=response.data["id"])
    assert note.owner == user

def test_user_cannot_access_others_note(auth_client, other_user):
    note = Note.objects.create(owner=other_user, title="bob private")

    response = auth_client.get(f"/api/notes/{note.id}/")

    assert response.status_code == 404

def test_filter_by_is_done(auth_client, user):
    Note.objects.create(owner=user, title="done", is_done=True)
    Note.objects.create(owner=user, title="not done", is_done=False)

    response = auth_client.get("/api/notes/?is_done=true")

    assert response.data["count"] == 1
    assert response.data["results"][0]["title"] == "done"