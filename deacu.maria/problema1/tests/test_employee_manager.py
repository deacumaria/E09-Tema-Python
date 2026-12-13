
from employee import Employee
from manager import Manager


def test_employee_constructor():
    employee = Employee("Ana", 5000)

    assert employee.name == "Ana"
    assert employee.salary == 5000
    assert employee.tasks == {}


def test_employee_modify_task():
    employee = Employee("Ana", 5000)

    employee.modify_task("Raport", "In progress")

    assert employee.tasks == {"Raport": "In progress"}


def test_employee_display_task(capsys):
    employee = Employee("Ana", 5000)

    employee.modify_task("Raport", "Done")
    employee.modify_task("Prezentare", "New")

    employee.display_task("Done")

    output = capsys.readouterr().out

    assert "Raport" in output
    assert "Prezentare" not in output


def test_manager_constructor_and_inheritance():
    manager = Manager(
        "Mara",
        7000,
        {"Planificare": "New"},
        "Team Lead",
        "E09_Echipa"
    )

    assert isinstance(manager, Employee)
    assert manager.name == "Mara"
    assert manager.salary == 7000
    assert manager.position == "Team Lead"
    assert manager.department == "E09_Echipa"
    assert manager.tasks == {"Planificare": "New"}


def test_manager_increments_counters():
    employee_count_before = Employee.emp_count
    manager_count_before = Manager.mgr_count

    manager = Manager(
        "Mara",
        7000,
        {"Planificare": "New"},
        "Team Lead",
        "E09_Echipa"
    )

    assert Employee.emp_count == employee_count_before + 1
    assert Manager.mgr_count == manager_count_before + 1


def test_manager_display_employee_shows_only_task_keys(capsys):
    manager = Manager(
        "Mara",
        7000,
        {"Planificare": "New", "Raport": "Done"},
        "Team Lead",
        "E09_Echipa"
    )

    manager.display_employee()

    output = capsys.readouterr().out

    assert "Planificare" in output
    assert "Raport" in output
    assert "Mara" not in output
    assert "7000" not in output
    assert "Team Lead" not in output
    assert "E09_Echipa" not in output

