import sys
def check_eligible (days):
    if days <= 7 and days > 0:
        return "eligible"
    else:
        return "not eligible"
    
if __name__ == "__main__":
    name=sys.argv[1]
    product=sys.argv[2]
    days=int(sys.argv[3])

    result =check_eligible(days)

    print("customer:",name)
    print("product",product)
    print("result:",result)
