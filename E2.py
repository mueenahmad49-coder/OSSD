
amount = 100.0
people = 3
share = amount / people          # 33.333
rounded_share = round(share, 2)  # 33.33
total_distributed = rounded_share * 3  # 99.99
missing_paisa = amount - total_distributed  # 0.01 (1 paisa)
print(f"Each gets Rupees{rounded_share}, missing paisa = {missing_paisa}")