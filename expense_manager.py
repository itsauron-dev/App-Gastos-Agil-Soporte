from expense import Expense

class ExpenseManager:
    """Clase para gestionar la lista de gastos operativos de infraestructura."""
    def __init__(self):
        self.expenses = []

    def add_expense(self, description: str, amount: float):
        try:
            new_expense = Expense(description, amount)
            self.expenses.append(new_expense)
            print("✅ Gasto de soporte técnico agregado con éxito.")
        except ValueError as e:
            print(f"❌ Error de validación: {e}")

    def show_expenses(self):
        if not self.expenses:
            print("No hay gastos operativos registrados en este momento.")
            return
        
        print("\n--- Registro de Gastos de Infraestructura ---")
        total = 0
        for expense in self.expenses:
            print(expense)
            total += expense.amount
        print(f"Total invertido: S/{total:.2f}\n")