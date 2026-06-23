def add_reminder(text):

    with open("reminders.txt", "a") as file:
        file.write(text + "\n")

def get_reminders():

    try:
        with open("reminders.txt", "r") as file:
            reminders = file.readlines()

        return [r.strip() for r in reminders]

    except FileNotFoundError:
        return []
    
add_reminder("Study DSA")
print(get_reminders())