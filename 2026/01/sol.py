input_file = 'input.txt'
lines = []

with open(input_file, 'r') as file:
    lines = file.readlines()

    
def find_three_ids(ids: list[int], most_common: bool) -> list[int]:
    id_counts = {}
    
    for id in ids:
        if id in id_counts:
            id_counts[id] += 1
        else:
            id_counts[id] = 1
    if most_common:
        sorted_ids = sorted(id_counts.items(), key=lambda x: x[1], reverse=True)
    else:
        sorted_ids = sorted(id_counts.items(), key=lambda x: x[1])
    return [id for id, _ in sorted_ids[:3]]

def multiply_three_ids(ids: list[int], most_common: bool) -> int:
    most_common_ids = find_three_ids(ids, most_common=most_common)
    product = 1
    
    for id in most_common_ids:
        product *= id
        
    return product

print(multiply_three_ids([int(line.strip()) for line in lines], most_common=True))
print(multiply_three_ids([int(line.strip()) for line in lines], most_common=False))