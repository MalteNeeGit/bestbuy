import products
import store

def list_all_products(choosen_store):
    """This function lists all products in the store"""
    sortiment = choosen_store.get_all_products()
    counter = 0
    for item in sortiment:
        counter += 1
        print(f" {counter}. {item.show()}")
    print()
    return sortiment

def show_total_amount(choosen_store):
    """Returns the requested_quantity of all listed and available products"""
    all_products = choosen_store.get_total_quantity()
    print(f"Total of {all_products} items in store\n")

def make_order(choosen_store):
    """iterates through the whole store and adds products to a shopping list, which will
    be called in the Store class to Order the product"""
    # Show the items in the Store
    sortiment = list_all_products(choosen_store)

    shopping_list = []
    while True:
        print("When you want to finish order, enter empty text.")
        user_product = input("Which product do you want? (enter number) ")
        user_product_amount = input("What amount do you want? ")

        if user_product == "" or user_product_amount == "":
            break

        #Create the shopping list
        try:
            user_product = int(user_product)
            user_product_amount = int(user_product_amount)
            user_product = sortiment[user_product - 1]
            users_shopping_choice = user_product, user_product_amount
            shopping_list.append(users_shopping_choice)
            print("Product added to list!\n")
        except (ValueError, IndexError):
            print("Error adding Product!")

    # Make the order:
    try:
        final_payment = 0
        total_price = choosen_store.order(shopping_list)
        final_payment += total_price
        print("*********")
        print(f"Order made! Total Payment: ${final_payment}\n")
    except Exception as e:
        print()
        print(e)
        print()

def start(choosen_store):
    """Like a main function which runs the menu and the user choices"""
    while True:
        print("Store Menu")
        print("__________")
        print("1. List all products in store\n"
              "2. Show total amount in store\n"
              "3. Make an order\n"
              "4. Quit\n")
        try:
            user_choice = int(input("Please choose a number: \n"))
        except ValueError:
            print("You have to put a number between 1-4")
            continue


        if user_choice == 1:
            list_all_products(choosen_store)

        elif user_choice == 2:
            show_total_amount(choosen_store)

        elif user_choice == 3:
            make_order(choosen_store)

        elif user_choice == 4:
            print("Goodbye!")
            break

def main():
    # setup initial stock of inventory
    product_list = [products.Product("MacBook Air M2", price=1450, quantity=100),
                    products.Product("Bose QuietComfort Earbuds", price=250, quantity=500),
                    products.Product("Google Pixel 7", price=500, quantity=250)
                    ]
    best_buy = store.Store(product_list)

    start(best_buy)

if __name__ == "__main__":
    main()