from datetime import datetime

def current_utc_time():
    return datetime.utcnow()

def update_task_status_count(user: dict,old_status: dict,new_status: dict) -> dict:
    task_status = user.get("task_status",{"pending":0,"active":0,"completed":0})
    if old_status in task_status:
        task_status[old_status] -= 1
    if new_status in task_status:
        task_status[new_status] += 1
    return task_status