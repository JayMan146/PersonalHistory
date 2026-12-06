import datetime
import PersonalHistory.src.journal_system as journal_system
import PersonalHistory.src.settings as settings
import argparse

def intialize_journals() -> None:
	"""Creates a single entry for today."""
	
	# get settings ready for new use
	settings.load_profile("default")

	# to allow the code later on that writes the message in the journal to be positioned better
	settings.USER_SETTINGS["format"]["writing_lines"] = 0
	
	# create journal entry for today
	initalize_date = datetime.date.today()

	argument_parser: argparse.ArgumentParser = argparse.ArgumentParser(
		prog="Personal History - Initialize",
		description="Creates the first entry for Personal History so it can be used."
	)

	# allow specification of date in command line
	argument_parser.add_argument("-d", "--first-entry-date", action="store", help="Initializes the first journal at the specified date, using ISO 8601 format (YYYY-MM-DD).")
	command_line_arguments = argument_parser.parse_args()

	if command_line_arguments.first_entry_date:
		try:
			initalize_date = datetime.date.fromisoformat(command_line_arguments.first_entry_date)
		except Exception:
			journal_system.output_to_console_by_level([
				settings.ConsoleOutput(
					[settings.ConsoleOutputLevels.MINIMUM, settings.ConsoleOutputLevels.MEDIUM, settings.ConsoleOutputLevels.MAXIMUM], 
					f"Date not recognized. Make sure it is in ISO 8601 format (YYYY-MM-DD)."
				)
			])
			return

	entry = journal_system.generate_entry(initalize_date, settings.USER_SETTINGS["format"]["header_suffix"], True)
	journal_system.write_entry(entry, initalize_date)
	
	# write start message
	first_journal_path: str = journal_system.convert_date_to_journal_path(initalize_date)[1]
	with open(first_journal_path, "a") as initialized_entry:
		initialized_entry.write("Welcome to your first journal! To use the program more from here, check out the [Usage section of the README](../PersonalHistory/README#usage), and other sections. If you want your journal to look different, try making your own settings profile. Feel free to delete this line and starting writing your Personal History.\n")
		
	journal_system.output_to_console_by_level([
		settings.ConsoleOutput(
			[settings.ConsoleOutputLevels.MINIMUM, settings.ConsoleOutputLevels.MEDIUM, settings.ConsoleOutputLevels.MAXIMUM], f"The journal system has been successfully initialized! Go check out your first file at \"{first_journal_path}\"!"
		)
	])
	
if __name__ == "__main__":
	intialize_journals()