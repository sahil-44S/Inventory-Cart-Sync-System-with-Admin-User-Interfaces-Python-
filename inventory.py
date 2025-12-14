import pandas as pd
import matplotlib.pyplot as plt

#Funtctions for the ADMIN portal    #

#to add items in inventory#
def add_item():
    df=pd.read_csv('E:\Inventory Project\inventory.csv')
    print(df.to_string(index=False))
    sno=int(input('\nPlease tell the serial no of item to add:'))
    name=input(' tell the name:')
    quantity=int(input('tell the quantity:'))
    price=int(input('Tell the price :'))
    df.loc[len(df)]=[sno,name, quantity, price]
    print('\nHere is the updated inventory \n',df.to_string(index=False))
    df.to_csv('E:\Inventory Project\inventory.csv', index=False)

#to view inventory
def view_inventory():
    df=pd.read_csv('E:\Inventory Project\inventory.csv')
    print('\nHere is the Inventory\n',df.to_string(index=False))

 #to update item   
def update_item():
    df=pd.read_csv('E:\Inventory Project\inventory.csv')
    print('\n',df.to_string(index=False))
    sno = int(input("Enter the serial number of item to update: "))
     #Check if user want to update name
    Ask1=input('Do you want to update Name \n  Y for Yes \n  N for No \n          :')
    if Ask1=="Y":
                   name = input("Enter new name: ")
                   df.iat[sno-1,1]=[name]
                   
    #Check if user want to update Quantity
    Ask2=input('Do you want to update Quantity \n  Y for Yes \n  N for No \n          :')
    if Ask2=="Y":
                   quantity = int(input("Enter new quantity: "))
                   df.iat[sno-1,2]=[quantity]
    #Check if user want to update Price
    Ask3=input('Do you want to update Price \n  Y for Yes \n  N for No \n          :')
    if Ask3=="Y":
                   price = float(input("Enter new price: "))
                   df.iat[sno-1,3]=[price]

        
    print(df.to_string(index=False))
    df.to_csv('E:\Inventory Project\inventory.csv', index=False)
    
    
    
    print("Item updated successfully!\n")

# To delete item
def delete_item():
    df=pd.read_csv('E:\Inventory Project\inventory.csv')
    print(df.to_string(index=False))
    sno=int(input('Please tell the serial no of item to be deleted:'))
    df=df.drop(sno-1)
    print(df.to_string(index=False))
    df.to_csv('E:\Inventory Project\inventory.csv',index=False)
    print("Item deleted successfully!\n")

# To show the bar graph
def graph():
    df=pd.read_csv('E:\Inventory Project\inventory.csv')
    choice=int(input('''\nWhat type of graph do you need..?\n 1. For name and quantity\n 2. For Name and price \n 
    Tell the option of your choice   :'''))
    
    if choice==1:
        plt.bar(df['name'],df['quantity'], color='red')
        plt.xlabel('Names')
        plt.ylabel('Quantity')
        plt.show()
    elif choice==2:
        plt.bar(df['name'],df['price'])
        plt.xlabel('Names')
        plt.ylabel('Prices')
        plt.show()
    else:
        print('Invalid Input entered')
    
        
## Code for the admin portal#     
    
def main():
    while True:
        print('▁'*40)
        print('''\n\nWelcome Admin..!!
        \n\nThis is the Admin portal for the Inventory Management system made by Sahil Sharma\n
          What would you like to do today ?''')

        print("\n--- Inventory Management ---")
        print("\t1. Add Item")
        print("\t2. View Inventory")
        print("\t3. Update Item")
        print("\t4. Delete Item")
        print("\t5. Visual representation of Inventory")
        print("\t6. Exit")
        choice = input("Enter choice: ")

        if choice == '1':
            add_item()
        elif choice == '2':
            view_inventory()
        elif choice == '3':
            update_item()
        elif choice == '4':
            delete_item()
        elif choice=='5':
            graph()
        elif choice == '6':
            print('Thanks for using our system')
            break
        else:
            print("Invalid choice! Try again.\n")

# Code for the User cart #   
def cart():
     df=pd.read_csv('E:\Inventory Project\inventory.csv')
     
     Df=pd.read_csv('E:\Inventory Project\cart.csv')
     n=0

     num=int(input('\nPlease tell the no of items you want to add in your cart :'))
     for i in range(0,num):
        sno=int(input('\nTell the serial number of the object to be added  :'))
        Q=int(input('Please tell the quantity of the product :'))
        data=df.loc[sno-1]
        Df.loc[n]=data
        Df.at[n,'quantity']=Q
        n=n+1
        df.at[sno-1,'quantity']=df.at[sno-1,'quantity']-Q
        Df.to_csv('E:\Inventory Project\cart.csv', index=False)
        df.to_csv('E:\Inventory Project\inventory.csv', index=False)
        
# Code for the further cart functions #
def User():
    Choice=input('\nNow, would you like to view you cart, modify it or exit,\n type V to view \n type M to modify \n Type E to exit\n            :')
    
    # To view Cart
    if Choice=="V":
        Df=pd.read_csv('E:\Inventory Project\cart.csv')
        print('\nHere is your cart\n',Df.to_string(index=False))
        print('▂'*40)
        
    # To do some changes
    elif Choice=="M":
        
        print("\n--- Cart Management ---")
        
        
        print("\t1. Update Item")
        print("\t2. Delete Item")
        print('\t3. Add more to cart')
        choice = input("Enter choice: ")

        if choice == '1':
            # updating item quantity in cart
            df=pd.read_csv('E:\Inventory Project\cart.csv')
            print(df.to_string(index=False))
            
            sno = int(input("\nEnter the serial number of item to update: "))
            #Check if user want to update Quantity
            Ask2=input('Do you want to update Quantity \n  Y for Yes \n  N for No \n          :')
            if Ask2=="Y":
               Quantity = int(input("Enter new quantity: "))
              
            if sno in df['sno'].values:
                df.loc[df['sno'] == sno, 'quantity'] = Quantity
            print('\nHere is you updated Cart\n',df.to_string(index=False))
            df.to_csv('E:\Inventory Project\cart.csv', index=False)


            print("Item updated successfully!\n")
            print('▂'*40)

        elif choice == '2':
            # deleting item from cart
            df=pd.read_csv('E:\Inventory Project\cart.csv')
            print(df.to_string(index=False))
            sno=int(input('Please tell the serial no of item to be deleted:'))
            df=df.drop(sno-1)
            print(df.to_string(index=False))
            df.to_csv('E:\Inventory Project\cart.csv',index=False)
            print("Item deleted successfully!\n")
            print('▂'*40)
        
        elif choice=="3":
            #Adding more items to cart
            df=pd.read_csv('E:\Inventory Project\inventory.csv')
            Df=pd.read_csv('E:\Inventory Project\cart.csv')
            print(df.to_string(index=False))
            l=len(Df)
            
            n=l
            num=int(input('\nPlease tell the no of items you want to add in your cart :'))
            for i in range(0,num):
                sno=int(input('Tell the serial number of the object to be added  :'))
                Q=int(input('please tell the quantity to be added :'))
                data=df.loc[sno-1]
                Df.loc[n]=data
                Df.at[n,'quantity']=Q
                n=n+1
                df.at[sno-1,'quantity']=df.at[sno-1,'quantity']-Q
                df.to_csv('E:\Inventory Project\inventory.csv',index=False)
                Df.to_csv('E:\Inventory Project\cart.csv', index=False)
            print('\n Item Added successfully\n',Df.to_string(index=False))
            print('▂'*40)
    elif Choice=="E":
        print("")
              
    else:
        print("Invalid choice! Try again.\n")

# Main code for the USER portal       
def user():
    print('▁'*40)
    print('\nWelcome user...!! \n This is the user interface of the Inventory Management system made by Sahil Sharma\n')
    C=input('Do you want to \n 1. modify your inventory\n 2. continue further\n    :')
    if C=='1':
        print('\nHere is the table of items present in the inventory :')
        if __name__=="__main__":
              view_inventory()
        cart()
 
        User()
    elif C=='2':
        User()
    else:
        print('Invalid input')
 
# The Code to start it all ###
def start():
    print('▂'*40)
    Start=input('\nWelcome.!!! \n Are you a User or Admin ?\n U for User\n A for Admin \n               :')
    if Start=="A":
        pas=input('please enter the password :')
        if pas=="root":
                  main()
        else:
            print('Invalid Password entered x__x')
    elif Start=="U":
        user()
if __name__=="__main__":
    start()

