STROKE = {"id": "s1", "tool": "pen", "color": "#000000", "size": 4, "points": [[1, 1], [5, 5]]}


def test_stroke_reaches_the_other_user_and_can_be_undone(client):
    with client.websocket_connect("/ws/ABC?name=A&client=a") as a:
        a.receive_json(), a.receive_json()  # init, users
        with client.websocket_connect("/ws/ABC?name=B&client=b") as b:
            b.receive_json(), b.receive_json()
            a.receive_json()  # users
            a.send_json({"type": "stroke", "stroke": STROKE})
            assert b.receive_json()["stroke"]["id"] == "s1"
            a.send_json({"type": "undo"})
            assert b.receive_json() == {"type": "remove", "id": "s1"}
