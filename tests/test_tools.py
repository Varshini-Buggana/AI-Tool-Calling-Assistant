from backend.tools import multiply_numbers, add_numbers

result1 = multiply_numbers.invoke({
    "a": 25,
    "b": 4
})

result2 = add_numbers.invoke({
    "a": 10,
    "b": 20
})

print("Multiplication:", result1)
print("Addition:", result2)