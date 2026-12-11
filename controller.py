# AI assistance: ChatGPT helped write this file.
from pathlib import Path
from PyQt6 import uic
from PyQt6.QtWidgets import QWidget
from model import VotingModel


class VotingController(QWidget):
    """Connect the voting form to the model."""

    def __init__(self) -> None:
        """Load the form and connect the Submit button."""
        super().__init__()
        ui_file = Path(__file__).with_name("project1_voting.ui")
        uic.loadUi(str(ui_file), self)
        self.__model = VotingModel()
        self.submitVoteButton.clicked.connect(self.submit_vote)

    def submit_vote(self) -> None:
        """Get the input and submit the vote."""
        voter_id = self.voterIdInput.text().strip()
        candidate = ""

        if self.johnRadioButton.isChecked():
            candidate = "John"
        elif self.janeRadioButton.isChecked():
            candidate = "Jane"

        try:
            self.__model.save_vote(voter_id, candidate)
            self.messageLabel.setText("Vote submitted.")
        except ValueError as error:
            self.messageLabel.setText(str(error))
        except OSError:
            self.messageLabel.setText("Could not open or save votes.csv.")