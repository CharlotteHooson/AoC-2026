from collections import Counter

def elf_item_sorter(item_Ids: list[int], most_common: bool = True) -> int:

    ids_and_ammount = Counter(item_Ids)
  
    ids_and_ammount_list = list(ids_and_ammount.items())
    ids_and_ammount_list.sort(key=lambda pair: pair[1], reverse=most_common)        
    most_relevant_three = ids_and_ammount_list[:3]

    product = most_relevant_three[0][0] * most_relevant_three[1][0] * most_relevant_three[2][0]

    return product

with open("./day_one_input.txt", "rt") as item_Ids:
    item_list = [int(line) for line in item_Ids.readlines()]

    print(elf_item_sorter(item_list))
    print(elf_item_sorter(item_list, False))