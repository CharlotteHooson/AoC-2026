from .day_one import elf_item_sorter
test_input = '''57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76'''
def test_day_one_part1_example():
    input_list = [int(line) for line in test_input.split("\n")]
    test_result = elf_item_sorter(input_list)
    assert test_result == 186276

def test_day_one_part2_example():
    input_list = [int(line) for line in test_input.split("\n")]
    test_result = elf_item_sorter(input_list, False)
    assert test_result == 193050

    pass