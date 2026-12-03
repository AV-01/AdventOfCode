with open("04.txt","r") as f:
    text = f.read().split("\n")

imp_parts = text[1:]
for i in range(0,len(imp_parts),2):
    tax_rate = float(imp_parts[i])
    total = float(imp_parts[i+1])
    pretax_price = total/(100.0 + tax_rate)
    tax_amount = pretax_price * tax_rate
    tax_amount = str(round(tax_amount,2))
    decimal_index = tax_amount.index(".")
    print(f"On your ${total} purchase, the tax amount was ${tax_amount[:decimal_index+3]}")