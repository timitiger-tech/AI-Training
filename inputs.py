 # User Input 

'''

Instead of declaring and initializing variables trough code,Python provides a way of asking a person for informaion.

This is called user input.

With this ability, data entered by a person is stored temporarily in the computer's memory through variables.

The input{} method enables the user to enter varibles data as shown in the example below:





'''

# Example 

num1= int(input('Enter first Integer Number :'))
num2= float(input('Enter first Decimal Number :'))
first_name = input('Enter your first Name :')
last_name = input('Enter your last Name :')

print('----------------------------------------------')
print(f'Integer Number : {num1}')
print(f'Decimal Number : {num2}')
print(f'Full Names : {last_name}/n')