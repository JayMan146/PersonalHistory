import PersonalHistory.src.journal_system as journal_system
import PersonalHistory.src.settings as settings
import traceback
import argparse

def easy_run() -> None:
	settings.load_current_selected_profile(use_defaults=True) # this must happen first	

	argument_parser: argparse.ArgumentParser = argparse.ArgumentParser(
		prog="Personal History - Easy Run",
		description="A quick way to use Personal History's main features."
	)
	argument_parser.add_argument("-p", "--ignore-photos", action="store_true", help="don't move photos")
	argument_parser.add_argument("-e", "--ignore-entries", action="store_true", help="don't write entries")
	argument_parser.add_argument("-t", "--ignore_today", action="store_true", help="don't write today's entry")
	command_line_arguments = argument_parser.parse_args()

	# move photos first (so they can be placed in the entries)
	if not command_line_arguments.ignore_photos:
		journal_system.move_photos_from_photo_locations()

	if not command_line_arguments.ignore_entries:
		journal_system.create_all_recent_missing_entries(command_line_arguments.ignore_today)

def handled_easy_run() -> None:
	try:
		easy_run()
	except FileNotFoundError as error:
		print(f"A file is missing. Double check the paths in settings and selected_profile.txt file and make sure selected_profile.txt exists. The full error is:\n{error}") # output, not debugging
		traceback.print_tb(error.__traceback__)
	except KeyError as error:
		print("Something was missing in a dictionary. Double check the README to make sure you have every setting in your settings file set. The full error is:\n{error}") # output, not debugging
		traceback.print_tb(error.__traceback__)
	except Exception as error:
		print(f"There's been a miscellaneous error:\n{error}") # output, not debugging
		traceback.print_tb(error.__traceback__)

if __name__ == "__main__":
	handled_easy_run()