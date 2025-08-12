class Employee:
    restaurant = "Amit Restaurant"

    def _init_(self, name, position, salary):
        self.name = name
        self.position = position
        self.salary = salary
        self.tasks = []

    def add_task(self, task):
        self.tasks.append(task)
        print(f"Task '{task}' has been added.")

    def remove_task(self, task):
        if task in self.tasks:
            self.tasks.remove(task)
            print(f"Task has been removed.")
        else:
            print(f"Task not found in task list.")

    def show_info(self):
        print(f"Name\n {self.name}")
        print(f"Position \n {self.position}")
        print(f"Salary \n {self.salary}$")
        print(f"Restaurant\n {Employee.restaurant}")

emp1 = Employee("Mahmoud", "Ai Engineer", 9999999)

emp1.add_task("Design ٍAi Model")
emp1.add_task("Write Documentation")
emp1.remove_task("Write Documentation")
emp1.show_info()