import exrex
import random

password_list = list(
    exrex.generate(
        r'(peter|belinda|mario|pooja)(0[1-9]|1[0-2])(0[1-9]|[12][0-9]|3[01])(0[0-9]|1[0-9]|20)'
    )
)

with open("zeng.br.task4.list", "w") as f:
    for password in password_list:
        f.write(f"{password}\n")
        
print(f"Randomly selected password: {random.choice(password_list)}")     
