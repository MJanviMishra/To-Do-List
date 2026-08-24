from database import (
    add_task,
    get_tasks,
    get_task,
    update_task,
    toggle_task,
    delete_task,
    clear_completed_tasks,
    get_statistics
)


class TaskManager:

    def create_task(self, title, description, priority, due_date):
        if not title.strip():
            return False

        add_task(
            title.strip(),
            description.strip(),
            priority,
            due_date.strip()
        )

        return True

    def get_all_tasks(self):
        return get_tasks()

    def get_single_task(self, task_id):
        return get_task(task_id)

    def edit_task(
        self,
        task_id,
        title,
        description,
        priority,
        due_date
    ):
        if not title.strip():
            return False

        update_task(
            task_id,
            title.strip(),
            description.strip(),
            priority,
            due_date.strip()
        )

        return True

    def change_status(self, task_id):
        toggle_task(task_id)

    def remove_task(self, task_id):
        delete_task(task_id)

    def remove_completed(self):
        clear_completed_tasks()

    def statistics(self):
        return get_statistics()