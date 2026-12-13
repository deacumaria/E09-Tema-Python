
from employee import Employee


class Manager(Employee):
    """Clasa Manager mosteneste clasa Employee."""

    mgr_count = 0

    def __init__(self, name, salary, task, position, department):
        super().__init__(name, salary)

        self.position = position
        self.department = department

        if isinstance(task, dict):
            self.tasks.update(task)
        elif isinstance(task, str):
            self.modify_task(task)
        else:
            for task_name in task:
                self.modify_task(task_name)

        Manager.mgr_count += 1

    def display_employee(self):
        """Afiseaza doar cheile taskurilor pentru X % 6 = 3."""
        print("Cheile taskurilor:", list(self.tasks.keys()))
