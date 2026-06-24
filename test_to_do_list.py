from to_do_list import making_task, asking

def test_making_task():
    task = making_task(1, "buy grocery", "no", "high")
    assert task["name"] == "buy grocery"
    assert task["id"] == 1
    assert task["priority"] == "high"