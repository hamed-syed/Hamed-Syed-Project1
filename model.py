import csv
from pathlib import Path


class VotingModel:
    """Save votes and check voter IDs."""

    def __init__(self) -> None:
        """Set the location of the CSV file."""
        self.__file_path = Path(__file__).with_name("votes.csv")

    def save_vote(self, voter_id: str, candidate: str) -> None:
        """Check the input and save the vote."""
        if not voter_id.isdigit():
            raise ValueError("Enter a voter ID using numbers only.")

        if candidate == "":
            raise ValueError("Select a candidate.")

        if self.__file_path.exists():
            with self.__file_path.open("r", newline="") as file:
                for row in csv.reader(file):
                    if row[0] == voter_id:
                        raise ValueError("This voter ID has already voted.")

        with self.__file_path.open("a", newline="") as file:
            writer = csv.writer(file)
            writer.writerow([voter_id, candidate])