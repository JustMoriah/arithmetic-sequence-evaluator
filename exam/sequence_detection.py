import pandas as pd

class SequenceValidator:
    def __init__(self, num_seq):
        # Store the list and convert to Pandas Series
        self.num_seq = num_seq
        self.series = pd.Series(num_seq)

    def check_and_print(self):
        # Calculate differences
        differences = self.series.diff().dropna()
        # Check if it's an arithmetic sequence
        if differences.nunique() == 1:
            print(f"The sequence '{self.num_seq}' follows an arithmetic progression.")
        else:
            print(f"The sequence '{self.num_seq}' does NOT follow an arithmetic progression.")

# Lists to evaluate
list_1 = [2, 5, 8, 11]
list_2 = [1, 3, 6, 9]

SequenceValidator(list_1).check_and_print()
SequenceValidator(list_2).check_and_print()