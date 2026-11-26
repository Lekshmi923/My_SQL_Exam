import mysql.connector
from mysql.connector import cursor


class Bank:
    def __init__(self):
        try:
            self.con=mysql.connector.connect(user="root",password="ROOT",host="localhost",database="bank_management")

        except Exception:
            print("Database connection failed")


    def create_account(self,customer_name,account_type,phone,balance):
        try:
            cursor=self.con.cursor()
            query="INSERT INTO accounts(customer_name,account_type,phone,balance) VALUES(%s,%s,%s,%s)"
            data=(customer_name,account_type,phone,balance)
            cursor.execute(query,data)
            self.con.commit()
            print("Account created successfully")

        except Exception:
            print("Account creation failed")

        finally:
            cursor.close()


    def view_accounts(self):
        try:
            cursor=self.con.cursor()
            query="SELECT * FROM accounts"
            cursor.execute(query)
            records=cursor.fetchall()
            if records:
                for row in records:
                    print(row)
            else:
                print("No records found")

        except Exception:
            print("Failed to view records")

        finally:
            cursor.close()


    def search_account(self,account_id):
        try:
            cursor = self.con.cursor()
            query = "SELECT * FROM accounts WHERE account_id=%s"
            data=(account_id,)
            cursor.execute(query,data)
            record = cursor.fetchone()
            if record:
                print(record)
            else:
                print("No record found")

        except Exception:
            print("Failed to view record")

        finally:
            cursor.close()


    def deposit(self,amount,account_id):
        try:
            cursor=self.con.cursor()
            query1=("UPDATE accounts SET balance=balance+%s WHERE account_id=%s")
            data1=(amount,account_id)
            cursor.execute(query1,data1)
            self.con.commit()
            query2 = "SELECT * FROM accounts WHERE account_id=%s"
            data2 = (account_id,)
            cursor.execute(query2, data2)
            if cursor.rowcount > 0:
                print("Amount deposited")
            else:
                print("No account found")

        except Exception:
            print("Failed to deposit")

        finally:
            cursor.close()


    def withdraw(self,amount,account_id):
        try:
            cursor = self.con.cursor()
            query1 = ("UPDATE accounts SET balance=balance-%s WHERE account_id=%s AND balance>=%s")
            data1 = (amount, account_id,amount)
            cursor.execute(query1, data1)
            self.con.commit()
            query2 = "SELECT * FROM accounts WHERE account_id=%s"
            data2 = (account_id,)
            cursor.execute(query2, data2)
            if cursor.rowcount > 0:
                print("Amount withdrawed")
            else:
                print("Insuffient balance")


        except Exception:
            print("Failed to withdraw")

        finally:
            cursor.close()


    def delete(self,account_id):
        try:
            cursor=self.con.cursor()
            query="DELETE FROM accounts WHERE account_id=%s"
            data=(account_id,)
            cursor.execute(query,data)
            self.con.commit()
            if cursor.rowcount>0:
                print("Account deleted successfully")
            else:
                print("No account found")

        except Exception:
            print("Account deletion failed")

        finally:
            cursor.close()


    def summary(self):
        try:
            cursor=self.con.cursor()
            query="SELECT COUNT(*),SUM(balance),AVG(balance) FROM accounts"
            cursor.execute(query)
            record=cursor.fetchone()
            if record:
                print("Total counts:",record[0])
                print("Total Sum:", record[1])
                print("Average balance:", record[2])


        except Exception:
            print("Error")

        finally:
            cursor.close()



b=Bank()

while True:
    print("Bank Management System")
    print("1.Create Account")
    print("2.Views All Account")
    print("3.Search Account")
    print("4.Deposit Amount")
    print("5.Withdraw Amount")
    print("6.Delete Account")
    print("7.Account Summary")
    print("8.Exit")

    ch=int(input("Enter the choice: "))

    if ch==1:
        customer_name=input("Enter the Customer Name: ")
        account_type=input("Enter the Account Type: ")
        phone=int(input("Enter the Phone Number:"))
        try:
            balance=float(input("Enter the Current Balance: "))
            if balance <= 0:
                print("balance cannot be zero")
            else:
                b.create_account(customer_name,account_type,phone,balance)
        except Exception:
            print("Enter valid balance:")

    if ch==2:
        b.view_accounts()

    if ch==3:
        account_id=int(input("Enter the Account ID: "))
        b.search_account(account_id)

    if ch==4:
        account_id=int(input("Enter the Account ID: "))
        amount=float(input("Enter the amount to be deposited: "))
        b.deposit(amount,account_id)

    if ch==5:
        account_id = int(input("Enter the Account ID: "))
        amount = float(input("Enter the amount to be withdrawed: "))
        b.withdraw(amount,account_id)

    if ch==6:
        account_id = int(input("Enter the Account ID: "))
        b.delete(account_id)

    if ch==7:
        b.summary()

    if ch==8:
        exit()












