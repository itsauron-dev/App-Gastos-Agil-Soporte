class Expense:
    """Clase que representa un gasto operativo de soporte técnico."""
    def __init__(self, description: str, amount: float):
        if amount <= 0:
            raise ValueError("El monto del gasto debe ser mayor a cero para ser registrado.")
        self.description = description
        self.amount = amount

    def __str__(self):
        return f"- {self.description}: S/{self.amount:.2f}"