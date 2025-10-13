def count_lines(filename):
    with open(filename,"r") as f:
        count = 0
        for i in f:
            count += 1
        return count
