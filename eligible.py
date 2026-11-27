def check_eligible (days):
    if days <= 7 and days > 0:
        return "eligible"
    else:
        return "not eligible"
    
if __name__ == "__main__":
    name=input("Enter name:")
    product=input("enter product name:")
    days=int(input("enter number of days"))

    result =check_eligible(days)

    print("customer:",name)
    print("product",product)
    print("result:",result)
