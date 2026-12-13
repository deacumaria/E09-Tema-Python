from employee import Employee
from manager import Manager


def main():
    # Datele specifice
    X = 15
    Y = 5
    team_id = "E09"

    # Calculele cerute
    number_of_managers = Y // 5
    number_of_tasks = 1  # Y/6 rotunjit la 1

    # Cream un obiect Employee
    employee = Employee("Alin", 5000)

    # Departamentul managerului
    # Inlocuiti "Echipa" cu numele de familie ale membrilor
    department = f"{team_id}_Deacu"

    # Cream taskurile managerului
    tasks = {
        "Task_1": "New"
    }

    # Cream obiectele Manager
    managers = []

    for i in range(number_of_managers):
        manager = Manager(
            name=f"Manager_{i + 1}",
            salary=7000,
            task=tasks,
            position="Team Lead",
            department=department
        )

        managers.append(manager)

    # Afisam rezultatele
    print(f"X = {X}, Y = {Y}")
    print(f"Numar manageri: {Manager.mgr_count}")
    print(f"Numar taskuri pentru fiecare manager: {number_of_tasks}")

    print("\n--- Employee ---")
    employee.display_employee()

    print("\n--- Manager ---")
    for manager in managers:
        manager.display_employee()

    print("\n--- emp_count pentru Employee ---")
    employee.display_emp_count()

    print("\n--- emp_count pentru Manager ---")
    managers[0].display_emp_count()

    print("\n--- mgr_count ---")
    print(Manager.mgr_count)


if __name__ == "__main__":
    main()
