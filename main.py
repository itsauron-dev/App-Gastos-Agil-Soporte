from expense_manager import ExpenseManager

def display_menu():
    print("\n=== Gestor Ágil de Gastos - Soporte Técnico ===")
    print("1. Registrar nuevo gasto (ej. cables, herramientas, viáticos)")
    print("2. Ver reporte de gastos")
    print("3. Salir del sistema")

def main():
    manager = ExpenseManager()
    
    while True:
        display_menu()
        choice = input("Seleccione una opción (1-3): ")
        
        if choice == '1':
            description = input("Ingrese la descripción del gasto: ")
            try:
                amount = float(input("Ingrese el monto en Soles: "))
                manager.add_expense(description, amount)
            except ValueError:
                print("❌ Error del sistema: Por favor, ingrese un valor numérico válido.")
                
        elif choice == '2':
            manager.show_expenses()
            
        elif choice == '3':
            print("Cerrando el sistema. ¡Buen turno de soporte!")
            break
        else:
            print("Opción no válida. Intente nuevamente.")

if __name__ == "__main__":
    main()