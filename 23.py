product=input("Enter the product name:")
OriginalPrice=int(input("Enter original price:"))
Discount=int(input("Enter Discount(in %):"))
DiscountedPrice=(OriginalPrice*Discount)/100
finalprice=OriginalPrice-DiscountedPrice
print("Discounted price of ",product, "is ", DiscountedPrice)
print("The price of product after", Discount, "is", finalprice)
print("The laptop of rupees ", finalprice, "is gifted to Srikumaran by his friend Revanth. YAYYYYYY!!!!")