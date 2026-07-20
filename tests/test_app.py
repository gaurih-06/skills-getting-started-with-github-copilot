from fastapi.testclient import TestClient

from src.app import app


def test_signup_and_unregister_participant():
    # Arrange
    client = TestClient(app)
    activity_name = "Chess Club"
    email = "newstudent@mergington.edu"

    # Act: sign up the participant for the activity
    signup_response = client.post(
        f"/activities/{activity_name}/signup",
        params={"email": email},
    )

    # Act: unregister the participant from the activity
    unregister_response = client.delete(
        f"/activities/{activity_name}/signup",
        params={"email": email},
    )

    # Assert: the signup and unregister requests succeeded
    assert signup_response.status_code == 200
    assert unregister_response.status_code == 200

    # Assert: the participant is no longer listed for the activity
    activities = client.get("/activities").json()
    assert email not in activities[activity_name]["participants"]
