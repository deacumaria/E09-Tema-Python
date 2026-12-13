
class Employee:
    """Clasa de baza pentru toti angajatii."""

    emp_count = 0

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary
        self.tasks = {}

        Employee.emp_count += 1

    def display_emp_count(self):
        """Afiseaza numarul total de angajati creati."""
        print(f"Numarul total de angajati este: {Employee.emp_count}")

    def display_employee(self):
        """Afiseaza numele si salariul angajatului."""
        print(f"Nume: {self.name}")
        print(f"Salariu: {self.salary}")

    def update_salary(self, new_salary):
        """Modifica salariul angajatului."""
        self.salary = new_salary

    def modify_task(self, task_name, status="New"):
        """Adauga un task sau modifica statusul unui task existent."""
        self.tasks[task_name] = status

    def display_task(self, status):
        """Afiseaza taskurile care au statusul specificat."""
        print(f"Taskuri cu statusul {status}:")

        for name, task_status in self.tasks.items():
            if task_status == status:
                print(name)
