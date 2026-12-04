expenses = []

def add_expense():
    montant = float(input("Montant : "))
    expenses.append(montant)
    print("Dépense ajoutée par Fanny !")

def view_expenses():
    print(expenses)

def show_total():
    print("Total :", sum(expenses))

def delete_expense():
    if expenses:
        expenses.pop()
        print("Supprimée.")
    else:
        print("Rien à supprimer.")

def show_average():
    if expenses:
        print("Moyenne :", sum(expenses) / len(expenses))
    else:
        print("Aucune dépense.")

def main():
    while True:
        print("\n===== EXPENSE TRACKER =====")
        print("1. Add an expense")
        print("2. View expenses")
        print("3. Show total")
        print("4. Exit")
        print("5. Delete an expense")
        print("6. Show average")
        choix = input("Choix : ")
        if choix == "1":
            add_expense()
        elif choix == "2":
            view_expenses()
        elif choix == "3":
            show_total()
        elif choix == "4":
            break
        elif choix == "5":
            delete_expense()
        elif choix == "6":
            show_average()

main()