import pytest
from solution import TaskManager

def test_create_task_success():
    tm = TaskManager()
    result = tm.create_task("Test task", "Description", 5)
    assert result["status"] == 201
    assert result["data"].title == "Test task"
    assert result["data"].priority == 5

def test_create_task_invalid_title():
    tm = TaskManager()
    result = tm.create_task("", "Description")
    assert result["status"] == 400
    assert "error" in result

def test_create_task_title_too_long():
    tm = TaskManager()
    result = tm.create_task("x" * 101, "Description")
    assert result["status"] == 400

def test_create_task_invalid_priority():
    tm = TaskManager()
    result = tm.create_task("Test", "Desc", 10)
    assert result["status"] == 400

def test_get_task_success():
    tm = TaskManager()
    create_result = tm.create_task("Test", "Desc")
    task_id = create_result["data"].id

    result = tm.get_task(task_id)
    assert result["status"] == 200
    assert result["data"].title == "Test"

def test_get_task_not_found():
    tm = TaskManager()
    result = tm.get_task(999)
    assert result["status"] == 404

def test_list_tasks_all():
    tm = TaskManager()
    tm.create_task("Task 1", priority=1)
    tm.create_task("Task 2", priority=3)

    result = tm.list_tasks()
    assert result["status"] == 200
    assert len(result["data"]) == 2

def test_list_tasks_filter_by_priority():
    tm = TaskManager()
    tm.create_task("Task 1", priority=1)
    tm.create_task("Task 2", priority=3)
    tm.create_task("Task 3", priority=1)

    result = tm.list_tasks(priority=1)
    assert result["status"] == 200
    assert len(result["data"]) == 2

def test_list_tasks_filter_by_status():
    tm = TaskManager()
    task1 = tm.create_task("Task 1")
    task_id = task1["data"].id
    tm.update_task_status(task_id, "done")
    tm.create_task("Task 2")

    result = tm.list_tasks(status="done")
    assert len(result["data"]) == 1

def test_update_task_status_success():
    tm = TaskManager()
    task = tm.create_task("Test")
    task_id = task["data"].id

    result = tm.update_task_status(task_id, "in_progress")
    assert result["status"] == 200
    assert result["data"].status == "in_progress"

def test_update_task_status_invalid():
    tm = TaskManager()
    task = tm.create_task("Test")
    task_id = task["data"].id

    result = tm.update_task_status(task_id, "invalid_status")
    assert result["status"] == 400

def test_update_task_not_found():
    tm = TaskManager()
    result = tm.update_task_status(999, "done")
    assert result["status"] == 404

def test_delete_task_success():
    tm = TaskManager()
    task = tm.create_task("Test")
    task_id = task["data"].id

    result = tm.delete_task(task_id)
    assert result["status"] == 204

    # Verify deleted
    get_result = tm.get_task(task_id)
    assert get_result["status"] == 404

def test_delete_task_not_found():
    tm = TaskManager()
    result = tm.delete_task(999)
    assert result["status"] == 404
