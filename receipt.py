import csv
from datetime import datetime


def read_dictionary(filename,key_column_index):
    products_dict = {}

    with open(filename,'rt') as csvfile:
        csvreader=csv.reader(csvfile,delimiter=',')
        next(csvreader)
        for row in csvreader:
            key_value = row[key_column_index]
            products_dict [key_value]=row
    return products_dict

def main():

    PRODUCT_NUM_INDEX=0
    NAME_INDEX=1
    PRICE_INDEX=2

    
    try:

        products_dict=read_dictionary('products.csv',PRODUCT_NUM_INDEX)
        print()
        print(f"Welcome to Viora's Store!")
        print()

        request_file = 'request.csv'
        with open(request_file, 'rt') as csvfile:
            csvreader=csv.reader(csvfile,delimiter=',')
            next(csvreader)

            total_items = 0
            subtotal = 0.0
            for row in csvreader:
                PRODUCT_ID = row[0]
                QUANTITY = row[1]
                TAX_RATE = .06

            
                product_info = products_dict[PRODUCT_ID]
                name = product_info[NAME_INDEX]
                price = product_info[PRICE_INDEX]
                total_items += int(QUANTITY)
                subtotal += float(price) * int(QUANTITY)
                tax=round(subtotal * TAX_RATE,2)
                total=subtotal + tax
                today=datetime.now()



                print(f"{name}: {QUANTITY} @ {price}")
            print()
            print(f"Number of Items: {total_items}")
            print(f"Subtotal: {subtotal:.2f}")
            print(f"Sales Tax: {tax:.2f}")
            print(f"Total: {total:.2f}")
            print()
            print(f"Thank you for shopping with Viora's Store!")
            print(today.strftime("%a %b %d %H:%M:%S %Y"))

    except FileNotFoundError as file_err:
        print("Error: missing file")
        print(file_err)

    except KeyError as key_err:
        print("Error: unknown product ID in the request.csv file")
        print(key_err)

    except PermissionError as perm_err:
        print("Error: permission denied")
        print(perm_err)
   




if __name__ == "__main__":
    main()

