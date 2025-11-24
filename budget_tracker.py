import os
import datetime

DATAFILE = os.path.expanduser("~/budget_data.txt")
class Transaction:
    def __init__(self, txntype, amt, category, description, datestr=None):
        self.type = txntype
        self.amt = float(amt)
        self.category = category
        self.description = description
        if datestr and str(datestr).strip():
           ds = datestr.strip()
           try:
               self.date = datetime.datetime.strptime(ds, '%Y-%m-%d')
           except Exception:
               self.date = datetime.datetime.now()
        else:
           self.date = datetime.datetime.now()

    def tocsvline(self):
        datestr = self.date.strftime('%Y-%m-%d')
        amt = f"{self.amt:.2f}"
        return f"{self.type},{amt},{self.category},{self.description},{datestr}\n"

    def __str__(self):
        sign = "+" if self.type == "Income" else "-"
        datedisplay = self.date.strftime('%Y-%m-%d')
        return f"  {datedisplay} | {sign}₹{self.amt:.2f} | Category: {self.category} | Note: {self.description}"

class BudgetTracker:
    def __init__(self):
        self.transactions = []
        self.loaddata()

    def loaddata(self):
       if not os.path.exists(DATAFILE):
        return
       with open(DATAFILE, 'r') as f:
        firstline = f.readline()
        if not firstline:
            return
        for raw in f:
            line = raw.strip()
            if not line:
                continue
            parts = [p.strip() for p in line.split(',')]
            if len(parts) < 4:
                continue
            if len(parts) == 5:
                try:
                    self.transactions.append(Transaction(parts[0], parts[1], parts[2], parts[3], parts[4]))
                except Exception:
                    continue
            elif len(parts) == 4:
                try:
                    self.transactions.append(Transaction(parts[0], parts[1], parts[2], parts[3], datestr=None))
                except Exception:
                    continue
            else:
                try:
                    probabledate = parts[-1]
                    firstthree = parts[:3]
                    descparts = parts[3:-1]
                    description = ",".join(descparts).strip()
                    self.transactions.append(Transaction(firstthree[0], firstthree[1], firstthree[2], description, probabledate))
                except Exception:
                    continue

    def savedata(self):
        with open(DATAFILE, 'w') as out:
            out.write("Type,Amt,Category,Description,Date\n")
            for t in self.transactions:
                line = t.tocsvline()
                out.write(line)

    def atrans(self, txntype, amt, category, description):
        try:
            amt = float(amt)
            if amt <= 0:
                print("Amount must be positive. Try again.")
                return
            newtx = Transaction(txntype, amt, category, description)
            self.transactions.append(newtx)
            self.savedata()
            print(f"{txntype} of rupees{amt:.2f} added. Thanks — your data is saved to {DATAFILE}")
        except ValueError:
            print("Invalid amount. Please enter a numeric value like 1200 or 99.50.")
        except Exception as e:
            print("Something went wrong when adding the transaction.")

    def gsum(self):
        totalincome = 0.0
        totalexpenses = 0.0
        for t in self.transactions:
            if t.type == 'Income':
                totalincome += t.amt
            else:
                totalexpenses += t.amt
        balance = totalincome - totalexpenses
        print("\n--- Budget Summary ---")
        print(f"Total Income: rupees {totalincome:.2f}")
        print(f"Total Expenses: -rupees{totalexpenses:.2f}")
        print("-" * 30)
        print(f"Current Balance: ruppes{balance:.2f}")
        print("-------------------------")

    def vtrans(self):
        if not self.transactions:
            print("\nNo transactions recorded yet. Start by adding one")
            return
        print("\n--- All Transactions ---")
        for idx in range(len(self.transactions)): 
            t = self.transactions[idx]
            print(f"[{idx+1}] {t}")
        print("----------------------------")

def mainmenu():
    tracker = BudgetTracker()
    while True:
        print("\n===== Budget Tracker Menu =====")
        print("1. Add Income")
        print("2. Add Expense")
        print("3. View Summary")
        print("4. View All Transactions")
        print("5. Exit")
        choice = input("Enter your choice (1-5): ").strip()
        if choice in ('1','2'):
            transtype = 'Income' if choice == '1' else 'Expense'
            print(f"\n--- Add {transtype} ---")
            amt = input("Enter amount: ₹").strip()
            category = input("Enter category (e.g., Salary, Rent, Groceries): ").strip()
            description = input("Enter description (optional): ").strip()
            tracker.atrans(transtype, amt, category or "Misc", description or "") 
        elif choice == '3':
            tracker.gsum()
        elif choice == '4':
            tracker.vtrans() 
        elif choice == '5':
            tracker.savedata()
            print(f"Thank you for using Budget Tracker Data has been saved to {DATAFILE}")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 5.")

mainmenu()
